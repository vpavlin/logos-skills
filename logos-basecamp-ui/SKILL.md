---
name: logos-basecamp-ui
description: "Design and review the LOOK and UX of Logos Basecamp apps (ui_qml modules) so they blend into Basecamp: the Logos design system (Logos.Theme / Logos.Controls / Logos.Layouts), how the official shell and apps are built, and the patterns of the Basecamp apps by designer xAlisher. Use whenever you write, change or review QML screens for Basecamp, design a new Basecamp app or page, pick a control (button, dropdown, picker, toggle, tabs, table, dialog), choose colours/typography/spacing, write UI copy (button labels, empty/error/loading states), or are asked for a UI/UX/design review or screenshot critique of a Basecamp app. Prevents the usual failure: stock grey Qt buttons, grey-box dropdowns, hard-coded hex colours, generic layouts. Ships qml-ui-lint.py (also usable as a Claude Code PostToolUse hook). Pairs with logos-basecamp-module (build/backend) and logos-app-review (full end-to-end review)."
---

# Logos Basecamp UI: look, patterns, review

Basecamp apps run inside the Basecamp shell, which imports **its own copy** of the Logos design system
into every app (`import Logos.Theme / Logos.Controls / Logos.Layouts / Logos.Icons` always resolves
to Basecamp's copy). An app that uses those tokens and controls follows the user's theme and density
and looks native. An app built from stock `QtQuick.Controls` looks like a grey Fusion dialog pasted
into a dark product. This skill covers what "native" means and how to check it.

The detail is in `reference/` (dated snapshot, file:line citations into the source repos):
- `reference/design-system.md`: every token (hex), the exact spec of each designed control, layouts,
  the 22 anti-patterns. Read it before styling anything.
- `reference/official-apps.md`: shell anatomy (what the app area owns), the official apps, the
  "blend into Basecamp" checklist (§5).
- `reference/alisher-apps.md`: xAlisher's Basecamp apps: visual and copy patterns, QML snippets for
  a Primary CTA, a segmented picker, a rich picker, status badges, status cards, empty states, a tx review.
- `reference/themes-journeys-headless.md`: theme.json and the published themes, his journey-audit
  method and the 11 recurring UX failures found in real Basecamp apps, headless screenshots, 32 review
  heuristics.

## The look in one paragraph

Dark, flat, warm-neutral. Page `background` `#171717`, panels `backgroundSecondary` `#262626` /
`surfaceRaised` `#232323` at radius 16, controls `#2F2F2F` / `#343434`, separated by 1 px hairlines
(`border` `#434343`, `borderSubtle` `#333333`), **no shadows, no gradients** (themes may add gradients
to two slots only). **One warm accent**: coral `primary` `#ED7B58`. Status colours only for status:
`success` `#49F563`, `warning` `#FEBC2E`, `error` `#FB3748`, `info` `#4A90E2`. Public Sans: titles
36/30/24 bold, body 14, all control text 12 Medium; monospace for addresses, hashes, ids, commands.
Spacing 4/8/12/16/20/40; page margin `Theme.pageMargin(width)` = 16/20/40. Hex values are for
recognising things in screenshots. **In code, use only the token names.**
(As of 2026-12-17: dark is the only built-in theme. Users install others (Aurora, Hacker, Catppuccin, light Paper Serif),
so any hard-coded colour shows up as an island that doesn't follow the theme.)

## Hard rules (a review fails on these)

1. **Only Logos controls for anything visible.** `LogosButton`, `LogosIconButton`, `LogosTextField` (in
   `LogosFormField`), `LogosComboBox`, `LogosSegmentedControl`, `LogosCheckbox`, `LogosRadioButton`,
   `LogosSwitch`, `LogosTabBar`/`LogosTabButton`, `LogosTable`, `LogosListRow`, `LogosMenu`,
   `LogosDialog`/`LogosWarningDialog`, `LogosToolTip`, `LogosScrollView`/`LogosScrollBar`, `LogosBadge`,
   `LogosStateView`, `LogosNotice`, `LogosToast`, `LogosText`. A stock `Button`/`ComboBox`/`TextField`/
   `ScrollBar` renders as a light-grey bevelled box: that is the "boring grey" look.
2. **Only `Theme.*` tokens.** No `"#262626"`, `"white"`, `Qt.rgba(0,0,0,.3)`. Use roles
   (`Theme.palette.textSecondary`, not `Theme.colors.gray400`). The same goes for sizes:
   `Theme.typography.*`, `Theme.spacing.*`, `Theme.size.*` (touch density scales them). For alpha, use
   `Qt.rgba(tok.r, tok.g, tok.b, a)` on a token.
3. **The main action is the filled coral Primary.** Exactly one `variant: LogosButton.Variant.Primary`
   per view or dialog, **last/right** (on a phone, stacked full width with the main action last).
   Everything else is Secondary (near-black `#262626`, 1 px `#434343` outline, white label, orange focus
   ring). A screen whose main action is a Secondary pill is the grey-button failure.
4. **Don't hide 2–5 choices in a dropdown.** Show them:
   - 2–4 short, equal options: `LogosSegmentedControl`, or a row of `LogosButton`s where the selected
     one is Primary (fee tiers Low/Market/Fast, rating 1–5).
   - Options that need explaining: radio rows, each with a one-line consequence, a green
     `LogosBadge` "Recommended" on the default, and an (i) `LogosInfoButton` for pros and cons.
   - Settings: a `LogosListRow` with `value` + chevron opening the list; on/off is a
     `LogosListRow { accessory: LogosSwitch {} }`.
   - Actions: a `LogosMenu` opened from a button (`popupUnder(button)`), with "…" on items that open
     more UI.
   - A `LogosComboBox` is right for long or dynamic lists (accounts, networks, topics). When the options
     are consequences ("Hide my IP (Tor)" / "Show my IP (local network only)"), put a hint line under it
     that changes with the choice, in `warning` for the riskier choice. For accounts and other identities, render a
     multi-line identity (name, mono short id + copy, provenance) in both the closed box and the rows
     (`reference/alisher-apps.md` §4.3).
5. **Paint the app's own background, full-bleed:** `LogosSurface { slot: "background"; color:
   Theme.palette.background }`, not a bare `Rectangle`, so gradient themes continue. No outer radius,
   border or window margin: the shell rounds the corners at 16 px and adds the gap.
6. **Build pages from `Logos.Layouts`** (pick by page type, see the table below), with
   `Theme.pageMargin(width)` padding. Never use a fixed `width: 560` or a 40 % column. Apps are shown at
   half window width side by side, and must work at **390 / 700 / 1280 px**. Don't add your own
   sidebar of apps, ☰ drawer, or title bar: the shell owns that chrome.
7. **Nothing needs hover**, nothing lives only in a tooltip, every tap target is ≥ 44 px under touch,
   icon-only buttons set `Accessible.name`, and focus stays visible (the orange ring).
8. **Text you didn't write is plain text.** `LogosText` defaults to PlainText; never put names,
   messages or backend errors through `StyledText`/`RichText`. Addresses and hashes use
   `elide: Text.ElideMiddle` plus a `LogosCopyButton`. The sandbox forbids `Qt.openUrlExternally`: links
   are copied, not opened.

## Which layout for which page

| Page | Use |
|---|---|
| App with several sections (wallet, settings) | `LogosSections` + `StackLayout` (no ☰ drawer, one way back) |
| Top-level page head | `LogosPageHeader`: 36 px title, one grey subtitle saying what it's for, search right |
| Deeper page with back/actions/⋯ | `LogosPageBar` |
| Inbox: the open item is the point | `LogosListDetail` |
| Table/thread with secondary detail | `LogosTable` (`priority`, `phoneCards`, `rowMenu`) in `LogosSidePanel` |
| Dashboard | `LogosCardGrid` of `LogosStatCard` (balanced: never 3+1), `LogosCardPair` |
| Form | `LogosFormLayout` + `LogosFormField` in `LogosScrollView`, max 720, labels beside or above |
| Steps / onboarding | `LogosWizard` (+ `LogosWelcome`), main button names the outcome |
| Settings | one column of `LogosListRow`s ≤ 720: chevron = goes somewhere, `value` = current, switch = on/off, destructive group last |
| Catalogue with filters | `LogosSidebarLayout` |
| Loading / empty / error | `LogosStateView` |

Skeletons: `reference/design-system.md` §4. The storybook's **Reference app** (a wallet) is the model.
The model shipped app is **Package Manager** (page header, category sidebar, sortable table, outlined
status pills).

## The patterns that make it look designed, not default

From xAlisher's apps (`reference/alisher-apps.md` §2, §5):

- **Header row**: H1 + one-sentence `textSecondary` purpose line, with a **status badge cluster**
  right-aligned on the same row (one `LogosBadge` per subsystem: network, Tor, player).
- **Colour means something.** Green = live/healthy, amber = in progress or riskier, red = needs
  action/destructive, grey = waiting. Orange = *the* action or *the* current thing (now-playing line,
  link, active tab, selected-row edge). If orange shows up on more than ~3 kinds of element, it has
  stopped meaning anything.
- **Status is an outlined, tinted, ALL-CAPS `LogosBadge`** (colour @18 % fill + colour border + colour
  text), never grey "Status: OK" text. Live gets a dot; waiting breathes (opacity pulse ~550–750 ms)
  instead of an unexplained spinner.
- **Status card**: `backgroundSecondary`, 1 px border, radius 8–16, 16 padding. The rows inside are: title + badge,
  tertiary purpose line, medium state title, secondary detail sentence. Rows inside a panel are recessed
  (`surfaceRecessed`) and lift on hover; the selected row gets a 3 px orange edge or `primary`@18 % fill.
- **Four grey text levels on purpose**: `text` (titles), `textSecondary` (explanations),
  `textTertiary` (meta, section labels, "Checked at 10:54:58."), `textMuted` (disabled/idle only, never
  for content someone has to read).
- **Machine values** are mono, middle-elided for display and one click to copy. A command meant to be
  copied is shown in full.
- **Empty states are never blank**: an icon, a title, a hint on what to do, and something useful (your
  own address, clickable suggestion tiles whose border turns orange on hover, a "+ Add" path).
- **Progressive disclosure**: an (i) dialog with sections WHAT IS IT / WHY IT MATTERS / HOW YOU GET
  ONE; raw values folded under "Details: …"; rare settings under "▸ Advanced".
- **Craft**: busy buttons keep their width ("Refresh" ↔ "Checking…"), animated dots get a fixed
  slot, every single-line label elides, motion is small (120 ms colour, 200 ms height).

## Words (copy is part of the design)

- Sentence case. Buttons are **outcome verbs**: "Go live", "Open RLN Membership", "Send this",
  "Resend with current fees", never "OK"/"Submit"/"Yes". While busy: a verb + "…" ("Checking…").
  Use a trailing "…" when another step follows ("Rename…").
- A confirm dialog title is a question naming the thing ("Remove this wallet?"). The body states the
  consequence ("Without your recovery phrase you can't get it back."). Cancel goes left as Secondary,
  the verb right as Primary. Irreversible actions need a typed word (`Type ERASE to confirm`).
  The DS has no red button (as of 2026-12-17); use `LogosListRow.destructive` / red menu item last.
- A disabled main button says why, right under it. A feature that doesn't work yet is a
  "not available yet" pill, never a switch that does nothing.
- **Honest states**: "—" for unknown, never 0. Never "Synchronized"/"Online"/✓ unless it is true
  (the most common real failure: a green "Online" while sends fail). "Not confirmed", not "Not sent",
  when it may be on chain. Show freshness. Degraded is not failed: "3 saved, will send when messaging is ready."
- Problems are written as **why → numbered steps → what happens next**. Errors name the real cause
  and one next action that works. Field errors are short sentences under the field, after the person acts.
- No developer ids in UI text (`chat_ui`, `evm.signing.approve`, `-1`, raw hex, exception strings)
  unless behind "Details".
- Security-sensitive flows get a review screen before signing: what leaves, to whom, on which
  network, the max cost, each call, and the line "Nothing is sent until it says yes." The safe choice is never the
  de-emphasised one ("Install anyway" must not be Primary).

## Doing a design review

1. **Lint first**: `python3 qml-ui-lint.py <app>/` (in this skill's directory). It catches raw controls,
   colour and size literals, small dropdowns, no or many Primary buttons, icon buttons without a name,
   rich text and `openUrlExternally`. Its errors are findings, and its warnings are leads to check.
2. **Look at it rendered** if at all possible; code review misses most of the look. Real Basecamp,
   under a private compositor, at 1280, 700 and 390 wide, at touch density for 700. The recipe (xAlisher's
   basecamp-headless-kit: inspector build, `bc-run.sh`, `ui.mjs shot:`, `app-audit.mjs` for overflow
   and < 44 px targets) is in `reference/themes-journeys-headless.md` §5. Use sway/Wayland: Qt
   `offscreen` draws every `LogosIcon` blank. For the Xvfb route see `logos-app-review` §3. Open every
   screenshot you cite and say what is on it.
3. **Walk the job as a newcomer**: first launch, empty state, happy path, then the failure branches
   (offline, not ready, bad input). On each screen ask: is the main action obvious and coral? Does
   every status tell the truth? Does each step show the next?
4. **Check one non-default theme** if a theme can be installed (a light one shows hard-coded colours at once).
5. **Write it up** with one finding per problem: **block / friction / nit**; where (file:line or
   screenshot); what the person hits, in one plain sentence (≤ 140 chars); the rule (this skill's rule
   number, or a `reference/` section); and **the concrete fix** (the control, token or copy to use,
   ideally a QML snippet). Name components, not people. Say what you did not check.

A design spec for a new screen should answer, per state: what the person sees, the exact words, the
token for each colour, what they do next, and what is deliberately absent
(`| State | What the person sees | What to do |`). This is xAlisher's README shape (`reference/alisher-apps.md` §3).

## The automatic check (hook)

`qml-ui-lint.py --hook` reads Claude Code's PostToolUse JSON and lints the `.qml` file that was
just written or edited. On errors it exits 2, so the agent sees the findings and fixes them in the
same turn. Warnings only show when you run it by hand. To enable it, put this in `~/.claude/settings.json`
or a project's `.claude/settings.json`:

```json
{ "hooks": { "PostToolUse": [ { "matcher": "Write|Edit|MultiEdit",
  "hooks": [ { "type": "command",
               "command": "python3 -I ~/.claude/skills/logos-basecamp-ui/qml-ui-lint.py --hook" } ] } ] } }
```

Mark a deliberate exception on its line with `// ui-lint: ok (<reason>)`. Files that define tokens
(`Theme*.qml`, `*Palette*.qml`, `*Tokens*.qml`) may hold hex.
A custom brand skin is legitimate (Peers keeps its own palette, the way Status does), but only as one token file whose values
cite their source. Screens then use only that file.

## Pitfalls

- **The DS's own default is restrained.** The designed `LogosComboBox` *is* a dark grey box
  (`#2F2F2F`, radius 4, accent only on focus), and a screen of Secondary `LogosButton`s *is* a row of
  grey pills (xAlisher's own Booth v0.2 screenshots show exactly that). Using DS controls is necessary
  but not sufficient. The Primary, the badges, the segmented pickers and the semantic colour are what make
  a screen look designed.
- Placeholder controls (Dialog, Menu, ListRow, Switch, SegmentedControl, all Layouts, as of
  2026-12-17) will change visually; use them anyway, and don't re-skin them locally.
- White on coral is about 2.8:1, and the DS accepts that for button labels. Don't ask an app to change the brand
  colour; keep small or thin text off orange instead.
- `LogosIconButton` has no `Accessible.name` by default. Chat shipped blank grey squares where icons
  failed to load, so check that each icon actually renders.
- Hosted apps run in their own QML engine with their own `Theme`. In the headless kit, reach them with
  `on:<objectName>::…`, not `eval:`.

## Sources

`logos-co/logos-design-system` (README, `docs/themes.md`, `docs/responsive.md`, `.claude/skills/
mobile-ready-ui`, storybook reference app), `logos-co/logos-basecamp`, `logos-co/logos-package-manager-ui`,
`logos-co/logos-chat-ui`; xAlisher's repos: rln-basecamp, booth-basecamp, receiver-basecamp,
peers-basecamp, feedback-bc, docs-logos, basecamp-address-book, logos-{eth,bitcoin,monero}-wallet-ui,
logos-keycard-ui, basecamp-themes, basecamp-experiments, bc-journeys, basecamp-headless-kit,
QML-to-vanilla-for-Status. Read as of 2026-12-17. The DS changes weekly, so re-check a token or
control spec against the current repo before arguing from it.
