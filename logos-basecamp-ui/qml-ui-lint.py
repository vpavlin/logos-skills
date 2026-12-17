#!/usr/bin/env python3
"""Flag QML that won't look like Basecamp: raw Qt controls, hard-coded colours and sizes, grey-box pickers.

The checks are the ones a design review would otherwise make by hand (see SKILL.md, "Hard rules"):

  error  raw-control     A stock QtQuick.Controls type (Button, ComboBox, TextField, ...) where a Logos*
                         control exists. Stock controls render as grey Basic/Fusion boxes. (warn when the
                         block restyles background/contentItem itself)
  error  hex-colour      A colour literal ("#262626", "white", Qt.rgba(0,0,0,.3)) instead of Theme.palette.*.
                         It won't follow the user's theme and is the usual source of "random grey".
  error  open-url        Qt.openUrlExternally: not allowed in the Basecamp sandbox (copy the link instead).
  warn   raw-text        Text / Label instead of LogosText (loses Public Sans, theme colour, PlainText).
  warn   size-literal    font.pixelSize / radius / spacing / margins as a number instead of a Theme token.
  warn   fixed-width     width / preferredWidth >= 200 as a number: breaks at 390 px and side-by-side.
  warn   rich-text       textFormat RichText / StyledText: never for text you didn't write.
  warn   small-combo     LogosComboBox with a literal model of 2-4 entries: use LogosSegmentedControl,
                         a row of LogosButtons (selected = Primary) or radio rows instead.
  warn   no-primary      Two or more LogosButtons in a file and none is Variant.Primary: the main action
                         is a grey pill.
  warn   many-primary    More than two Variant.Primary buttons in one file: one primary per view/dialog.
  warn   icon-name       LogosIconButton without Accessible.name.

Silence a line with a trailing `// ui-lint: ok (<reason>)`. Files that DEFINE tokens (Theme*.qml,
*Palette*.qml, *Tokens*.qml) are skipped for hex-colour and size-literal.

  qml-ui-lint.py FILE_OR_DIR...        report; exit 1 if any error (directories skip tests/, fixtures/,
                                       storybook/, vendor/; name a file to lint it anyway)
  qml-ui-lint.py --strict PATH...      exit 1 on warnings too
  qml-ui-lint.py --hook                Claude Code PostToolUse hook: reads the hook JSON on stdin, lints
                                       the edited .qml file, exits 2 (feedback to the agent) on errors
"""
import json, os, re, sys

RAW_CONTROLS = {
    "Button": "LogosButton (variant: LogosButton.Variant.Primary for the main action)",
    "RoundButton": "LogosIconButton",
    "ToolButton": "LogosIconButton / LogosToolButton",
    "ComboBox": "LogosComboBox, or better LogosSegmentedControl / radio rows for few options",
    "TextField": "LogosTextField inside a LogosFormField",
    "TextArea": "LogosTextArea",
    "CheckBox": "LogosCheckbox",
    "RadioButton": "LogosRadioButton",
    "Switch": "LogosSwitch (as LogosListRow.accessory)",
    "Slider": "LogosSlider",
    "SpinBox": "LogosSpinBox",
    "ProgressBar": "LogosProgressBar",
    "BusyIndicator": "LogosSpinner",
    "TabBar": "LogosTabBar",
    "TabButton": "LogosTabButton",
    "Menu": "LogosMenu",
    "MenuItem": "LogosMenuItem",
    "Dialog": "LogosDialog / LogosWarningDialog",
    "ToolTip": "LogosToolTip (and never information only in a tooltip)",
    "ScrollBar": "LogosScrollBar",
    "ScrollView": "LogosScrollView",
    "ItemDelegate": "LogosItemDelegate / LogosListRow",
    "Frame": "LogosFrame",
    "GroupBox": "LogosGroupBox",
}
RAW_TEXT = {"Text": "LogosText", "Label": "LogosText"}
NAMED_COLOURS = ("white|black|gray|grey|lightgray|lightgrey|darkgray|darkgrey|red|green|blue|orange|"
                 "yellow|silver|whitesmoke|gainsboro|dimgray|dimgrey")

TYPE_OPEN = re.compile(r'(?<![\w.])([A-Z]\w*)\s*\{')
HEX_STR = re.compile(r'["\']#[0-9a-fA-F]{3,8}["\']')
NAMED_STR = re.compile(r'(?:color|colour|Color)\s*:\s*["\'](%s)["\']' % NAMED_COLOURS, re.I)
QT_RGBA = re.compile(r'\bQt\.(rgba|hsla|hsva|rgb)\s*\(\s*[\d.]')   # numeric literal; Qt.rgba(tok.r, tok.g, tok.b, a) is the DS idiom
SIZE_LIT = re.compile(r'\b(font\.pixelSize|font\.pointSize|radius|spacing|(?:anchors\.)?(?:\w*[mM]argins?)|'
                      r'(?:left|right|top|bottom)?[pP]adding)\s*:\s*(\d+(?:\.\d+)?)\s*(?:;|$|//)')
FIXED_W = re.compile(r'\b(width|Layout\.preferredWidth|Layout\.minimumWidth|implicitWidth)\s*:\s*(\d{3,})\s*(?:;|$|//)')
RICH = re.compile(r'textFormat\s*:\s*Text\.(RichText|StyledText)')
OPEN_URL = re.compile(r'\bQt\.openUrlExternally\b')
SKIP_DIRS = {'.git', 'build', 'result', 'node_modules', 'tests', 'test', 'fixtures', 'storybook', 'third_party', 'vendor'}
OK_MARK = re.compile(r'//\s*ui-lint:\s*ok')

def blank(src, strings=True):
    """Replace comments (and string contents if `strings`) with spaces, keeping offsets and newlines."""
    out, i, n = list(src), 0, len(src)
    while i < n:
        c = src[i]
        if src.startswith('//', i):
            j = src.find('\n', i); j = n if j < 0 else j
            for k in range(i, j): out[k] = ' '
            i = j
        elif src.startswith('/*', i):
            j = src.find('*/', i + 2); j = n if j < 0 else j + 2
            for k in range(i, j):
                if src[k] != '\n': out[k] = ' '
            i = j
        elif c in '"\'`':
            j = i + 1
            while j < n and src[j] != c:
                j += 2 if src[j] == '\\' else 1
            if strings:
                for k in range(i + 1, min(j, n)):
                    if src[k] != '\n': out[k] = ' '
            i = j + 1
        else:
            i += 1
    return ''.join(out)

def block_end(code, brace):
    depth = 0
    for i in range(brace, len(code)):
        if code[i] == '{': depth += 1
        elif code[i] == '}':
            depth -= 1
            if depth == 0: return i
    return len(code)

def lint(path, src):
    findings = []
    lines = src.split('\n')
    code = blank(src)                 # comments + string contents blanked
    nocomment = blank(src, strings=False)
    base = os.path.basename(path)
    token_file = bool(re.search(r'(Theme|Palette|Tokens?|Colou?rs)\w*\.qml$', base))
    line_of = lambda off: code.count('\n', 0, off) + 1

    def add(off_or_line, level, rule, msg, is_line=False):
        ln = off_or_line if is_line else line_of(off_or_line)
        if ln - 1 < len(lines) and OK_MARK.search(lines[ln - 1]): return
        findings.append((path, ln, level, rule, msg))

    # imports: are QtQuick.Controls imported at all? (a type named Button could be an app component)
    controls_imported = re.search(r'^\s*import\s+QtQuick\.Controls\b', code, re.M) is not None
    local_types = {os.path.splitext(f)[0] for f in os.listdir(os.path.dirname(path) or '.')
                   if f.endswith('.qml')} if os.path.exists(path) else set()
    inline = set(re.findall(r'\bcomponent\s+(\w+)\s*:', code))

    buttons, primaries = 0, 0
    for m in TYPE_OPEN.finditer(code):
        t = m.group(1)
        if t in local_types or t in inline: continue
        if t in RAW_CONTROLS and controls_imported:
            body = code[m.end():block_end(code, m.end() - 1)]
            if re.search(r'^\s*(background|contentItem|indicator|handle)\s*:', body, re.M):
                add(m.start(), 'warn', 'raw-control', f'{t} restyled by hand: prefer {RAW_CONTROLS[t]} '
                    '(a hand-styled copy drifts from the theme and misses focus/touch rules)')
            else:
                add(m.start(), 'error', 'raw-control', f'{t} renders as a stock grey control; use {RAW_CONTROLS[t]}')
        elif t in RAW_TEXT:
            add(m.start(), 'warn', 'raw-text', f'{t}: use LogosText (Public Sans, theme colour, PlainText by default)')
        elif t == 'LogosButton':
            buttons += 1
            body = nocomment[m.end():block_end(code, m.end() - 1)]
            if re.search(r'Variant\.Primary', body): primaries += 1
        elif t == 'LogosIconButton':
            body = code[m.end():block_end(code, m.end() - 1)]
            if 'Accessible.name' not in body:
                add(m.start(), 'warn', 'icon-name', 'LogosIconButton has no Accessible.name (screen readers get nothing)')
        elif t == 'LogosComboBox':
            body = nocomment[m.end():block_end(code, m.end() - 1)]
            mm = re.search(r'\bmodel\s*:\s*\[([^\]]*)\]', body)
            if mm:
                n = len([x for x in re.split(r',(?![^\[]*\])', mm.group(1)) if x.strip()])
                if 2 <= n <= 4:
                    add(m.start(), 'warn', 'small-combo',
                        f'dropdown with {n} options: show them (LogosSegmentedControl, a row of LogosButtons with '
                        'the selected one Primary, or radio rows); a combo is OK only with consequence-phrased '
                        'options plus a hint line under it')

    if buttons >= 2 and primaries == 0:
        add(1, 'warn', 'no-primary', f'{buttons} LogosButtons and none is Variant.Primary: if this view or dialog has a main action, '
            'make it the filled coral Primary (last/right)', is_line=True)
    if primaries > 2:
        add(1, 'warn', 'many-primary', f'{primaries} Primary buttons: one per view or dialog, the rest Secondary', is_line=True)

    for m in OPEN_URL.finditer(code):
        add(m.start(), 'error', 'open-url', 'Qt.openUrlExternally is blocked in the Basecamp sandbox; offer a copy button')
    for m in RICH.finditer(code):
        add(m.start(), 'warn', 'rich-text', f'Text.{m.group(1)}: only for strings you wrote, never names/messages/backend text')

    if not token_file:
        for m in HEX_STR.finditer(nocomment):
            add(m.start(), 'error', 'hex-colour', f'colour literal {m.group(0)}: use a Theme.palette.* role')
        for m in NAMED_STR.finditer(nocomment):
            add(m.start(), 'error', 'hex-colour', f'named colour "{m.group(1)}": use a Theme.palette.* role')
        for m in QT_RGBA.finditer(code):
            add(m.start(), 'error', 'hex-colour', f'Qt.{m.group(1)}() with literal numbers: use a Theme.palette.* role '
                '(Theme.palette.scrim, or Qt.rgba(tok.r, tok.g, tok.b, alpha) from a token)')
        for m in SIZE_LIT.finditer(code):
            if float(m.group(2)) in (0, 1): continue
            add(m.start(), 'warn', 'size-literal',
                f'{m.group(1)}: {m.group(2)}: use Theme.typography.* / Theme.spacing.* / Theme.size.* so density and themes apply')
    for m in FIXED_W.finditer(code):
        if int(m.group(2)) >= 200:
            add(m.start(), 'warn', 'fixed-width',
                f'{m.group(1)}: {m.group(2)}: use Layout.fillWidth or Math.min(preferred, parent.width - 2*Theme.pageMargin(parent.width))')
    return findings

def qml_files(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith('.')]
                for f in sorted(files):
                    if f.endswith('.qml'): yield os.path.join(root, f)
        elif p.endswith('.qml'):
            yield p

def run(paths):
    out = []
    for f in qml_files(paths):
        try:
            with open(f, encoding='utf-8', errors='replace') as fh: out += lint(f, fh.read())
        except OSError as e:
            print(f'{f}: cannot read: {e}', file=sys.stderr)
    return out

def fmt(fs):
    return '\n'.join(f'{p}:{ln}: {lvl}: [{rule}] {msg}' for p, ln, lvl, rule, msg in fs)

def main(argv):
    if '--hook' in argv:
        try:
            data = json.load(sys.stdin)
        except ValueError:
            return 0
        ti = data.get('tool_input') or {}
        path = ti.get('file_path') or ti.get('notebook_path') or ''
        if not path.endswith('.qml') or not os.path.exists(path):
            return 0
        fs = run([path])
        errs = [f for f in fs if f[2] == 'error']
        if errs:
            warns = len(fs) - len(errs)
            print('Basecamp UI lint (logos-basecamp-ui skill) found problems in the file you just edited:\n'
                  + fmt(errs[:15]) + (f'\n... {len(errs) - 15} more' if len(errs) > 15 else '')
                  + (f'\n(+{warns} warnings: run qml-ui-lint.py {path} to see them)' if warns else '')
                  + '\nFix the errors (or mark a deliberate exception with `// ui-lint: ok (<reason>)`).',
                  file=sys.stderr)
            return 2
        return 0
    strict = '--strict' in argv
    paths = [a for a in argv if not a.startswith('--')] or ['.']
    fs = run(paths)
    if fs: print(fmt(fs))
    e = sum(1 for f in fs if f[2] == 'error'); w = len(fs) - e
    print(f'{e} error(s), {w} warning(s)', file=sys.stderr)
    return 1 if e or (strict and w) else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
