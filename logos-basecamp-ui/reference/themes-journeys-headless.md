# 04 · Alisher (xAlisher): Basecamp theming, experiments, Status heritage, journeys and review process

> Snapshot as of 2026-12-17 (logos-design-system @ 2026-12-16). Paths are `<org>/<repo>/<path>:<line>` in the
> named GitHub repos; line numbers drift, so re-check before quoting one as current.

Research notes for a reviewer agent that critiques Logos Basecamp app designs. Source repos (read-only)
live under ``. Short path prefixes used below:

| Prefix | Repo |
|---|---|
| `themes/` | `xAlisher/basecamp-themes/` |
| `exp/` | `xAlisher/basecamp-experiments/` |
| `status/` | `xAlisher/QML-to-vanilla-for-Status/` |
| `bcj/` | `xAlisher/bc-journeys/` |
| `hk/` | `xAlisher/basecamp-headless-kit/` |

Citations are `file:line`. Screenshots were opened and looked at; what they show is described in place.

---

## 0. What these repos say about Alisher

- **His questions are about outcomes.** bc-journeys asks "can a person do this today?" (`bcj/journeys.yaml:1`).
  A step is graded on six user checks, and "a journey is as good as its worst step" (`bcj/README.md:5-7`).
- **He works with agents and writes the rules down.** Most of his repos have a builder/auditor
  agent split (`status/docs/audit/AUDITOR.md`), a Claude Code skill (`hk/SKILL.md`) or agent-drafted
  scenarios that he reviews once (`bcj/scenarios/README.md:52-54`). Each rule says what it cost to learn:
  "every rule in it cost us a debugging cycle once" (`hk/README.md:6-7`).
- **His writing style is part of the design language.** Sentences are short and plain. He avoids
  jargon and em dashes, and keeps reasons under 140 characters (`bcj/README.md:127-129`). He names repos
  and issues, never teams ("It is not a verdict on any team", `bcj/README.md:11-12`, `:218`).
- **Every claim needs evidence.** Each friction/block check carries a screenshot path, an issue and
  a one-sentence reason. The rule is "Say what you saw, not what was promised" (`hk/SKILL.md:231-232`).
- **He grounds his rules in standards.** Each UX rule cites Nielsen, Smith & Mosier, ISO 9241-110,
  WCAG 2.2, GOV.UK, Apple/GNOME/Microsoft HIGs (`bcj/rules/*.md` front matter).
- **He goes from observation to a prototype on a fork.** Examples: the mining plan
  (`bcj/decisions.yaml:267-276`), the after-download modal (`:251-264`), onboarding pages (`:280-288`),
  themes, the desktop shell and touch targets (`bcj/journeys.yaml` f-make-yours, f-phone cards).

---

## 1. Basecamp theme tokens (theme.json)

### 1.1 Format (v1, what ships in Basecamp 0.4.x)

The spec is `exp/design-system/docs/theming/README.md`. The upstream copy is
`logos-design-system/docs/themes.md`, linked from `themes/README.md:23-24`.

- **What a theme is.** One UTF-8 JSON file holding only data: colours, corner rounding and a font
  *name*. It cannot contain code, QML, scripts, font files or images (`.../theming/README.md:11-14`).
- **Fallback.** Every value is optional except the identity fields. Anything left out falls back
  token by token to **Logos Dark**, so a three-line theme is valid (`:16-17`).
  `themes/README.md:25` adds: "Basecamp currently applies colours only."
- **Top-level fields** (`:53-64`):
  - `formatVersion`: required, int ≥1.
  - `id`: required, `<author>.<name>`, lowercase, ≤64 characters; `dark` is reserved.
  - `name`: required, 1–40 characters.
  - `author`: required, 1–40 characters, shown as "*Name* by author".
  - `mode`: required, `dark|light`. Apps read it as `Theme.isDark` to pick matching assets.
  - `palette`, `radius`, `typography`.
  - `spacing`: reserved, validated but **not applied**.
  - `$schema`.
- **Colour syntax** is `#RRGGBB` or `#RRGGBBAA` with **alpha last** (CSS/Figma order). Basecamp
  converts to Qt's `#AARRGGBB` (`:71-73`).
- **65 palette tokens, as roles rather than colours** (`:76-95`):

| Group | Tokens |
|---|---|
| Backgrounds | `background` `backgroundSecondary` (sidebar) `backgroundTertiary` `backgroundElevated` `backgroundMuted` `backgroundBlack` `backgroundInset` `backgroundButton` |
| Surfaces | `surface` `surfaceRaised` `surfaceInteractiveHover` `surfaceRecessed` `surfaceContrast` |
| Text | `text` `textSecondary` `textSubtle` `textTertiary` `textPlaceholder` `textMuted` (headings → hints → disabled) |
| Borders | `border` `borderSecondary` `borderTertiary` `borderTertiaryMuted`† `borderSubtle` `borderHairline` `borderGlyph` `borderInteractive` `borderDark` `borderStrong` |
| Primary | `primary` `primaryHover` `primaryPressed` `primarySoft` `primaryBorder`† `primaryForeground` (text/glyphs **on** a primary fill) |
| Accent | `accentOrange` `accentOrangeMid` `accentOrangeDeep` `accentBurntOrange` `accentYellowSoft` `accentForeground`. Used for selection: active sidebar button, chips, badges |
| Status | `success(Hover/Pressed/Border)` `error(Hover/Pressed/Border)` `warning(Hover/Border)` `info` `notification` |
| Brand | `brandMark`, which tints the Basecamp logo |
| States & overlays | `hover` `pressed` `disabled` `focus` `glassOverlay` `glassStrong` `overlayDark` `overlayLight` `overlayOrange` `scrim` |

  † Derived tokens: `primaryBorder` = `primary` at 40 %, `borderTertiaryMuted` = `borderTertiary` at
  20 % (`:91-92`). Names like `accentOrange` and `backgroundBlack` are **roles**: "in a green theme,
  `accentOrange` is your green" (`:94-95`).
- **Radius** (`:99-105`):
  - `scale` runs 0–1 and multiplies every corner.
  - Each step can be overridden: `tiny/small/medium/large/xlarge/pill`, defaults 2/4/6/8/16/999 px.
  - Radio buttons and the spinner stay round "on purpose: their shape carries meaning".
  - The implementation is in `exp/design-system/src/qml/Logos/Theme/Spacing.qml:12-30`.
- **Typography** (`:109-120`):
  - `family` and `monoFamily` take a fallback chain of up to 8 names.
  - The fonts must already be installed. If none is, the bundled **Public Sans** is used, and Settings
    says which font was asked for and which one is in use.
  - `sizes` and `weights` are reserved and not applied.
  - The DS type scale is in `exp/design-system/src/qml/Logos/Theme/Typography.qml:59-71`: weights
    400/500/700; sizes mainTitle 256, pageTitle 36, title 30, panelTitle 24, subtitle 16, primary 14,
    secondary 12, badge 8.
- **Processing** (`:124-137`):
  - Files over 64 KiB are rejected.
  - Bad identity fields reject the theme. Everything else is forgiving: drop, clamp, warn.
  - **Readability check:** contrast is measured for `text`/`background`, `text`/`surface`,
    `textSecondary`/`background` and `primary`/`background`. Anything below 3:1 is flagged.
- **Sharing checklist** (`:165-170`):
  - `text` on `background` ≥ 4.5:1; `primary` on `background` ≥ 3:1.
  - `primaryForeground` is legible on `primary`, and `accentForeground` on `accentOrange`.
  - `brandMark` is visible on `background` and on the sidebar.
  - The author has looked at Settings, the welcome page and the sidebar, with an item both selected and idle.
- **Lifecycle** (`:141-146`):
  - The shell restyles immediately.
  - **Apps that use the DS run in their own process and pick up the theme on the next start.**
    A reviewer should expect a mixed-theme state until a restart.

### 1.2 Built-in Logos Dark (the baseline every theme falls back to)

Source: `exp/design-system/src/qml/Logos/Theme/DarkTheme.qml:6-83` plus `ColorPalette.qml:21-84`.

| Token | Value | Token | Value |
|---|---|---|---|
| background | gray900 `#171717` | text | white `#FFFFFF` |
| backgroundSecondary (sidebar) | gray850 `#262626` | textSecondary | gray400 `#A4A4A4` |
| backgroundTertiary | gray875 `#1C1C1C` | textTertiary | gray500 `#969696` |
| backgroundElevated | gray950 `#0E121B` | textPlaceholder | gray600 `#717784` |
| backgroundInset | gray925 `#141414` | textMuted | gray700 `#5C5C5C` |
| backgroundButton | gray340 `#2F2F2F` | border / borderInteractive | gray300 `#434343` |
| surface | gray320 `#343434` | borderStrong | gray350 `#515151` |
| surfaceRaised | gray360 `#232323` | primary / accentOrange | orange300 `#ED7B58` |
| surfaceInteractiveHover | gray300 `#434343` | primaryHover | orange500 `#F55702` |
| primaryPressed | orange800 `#8F3C03` | primarySoft | peach100 `#FFD5C0` |
| accentOrangeMid | orange350 `#FF6F42` | accentOrangeDeep | orange450 `#FF4911` |
| accentBurntOrange | orange700 `#BF5104` | accentYellowSoft | yellow300 `#EEF083` |
| success | green500 `#49F563` | error / notification | red500 `#FB3748` |
| warning | yellow400 `#FEBC2E` | info | blue400 `#4A90E2` |
| focus | orange400 `#FF8800` | scrim | black 50 % |
| primaryForeground | white | accentForeground | black |

In short, Dark is **neutral grey layers with a warm burnt-orange accent** and saturated status colours.
`status/src/tokens/basecamp-dark.css:1-4` describes it as "Orange-accented, grey-scale dark with warm
burnt orange primary". Its typography is Inter + Roboto Mono, 15/14/13/12/10 px, radius 8, padding
16/24/32 (`:142-163`).

### 1.3 The four published themes (`themes/*/theme.json`)

`themes/README.md:5-10` lists the themes. All are `mode: dark`.

**Aurora** (`themes/aurora/theme.json:1-39`, author Alisher). Violet night with a coral-pink primary.
It sets only 29 tokens, so status colours come from Dark.

| Role | Hex |
|---|---|
| background / Secondary / Tertiary / Elevated / Muted | `#0E0B1A` `#15102A` `#1B1533` `#1E1738` `#2A2148` |
| inset / button / black | `#1B1533` `#221A3D` `#0B0916` |
| surface / Raised / InteractiveHover / Recessed | `#221A3D` `#2A2148` `#33285A` `#171230` |
| text → placeholder | `#F2EEFF` `#C9C0E8` `#B3A9D6` `#9C92C4` muted `#7A7099` placeholder `#6E6590` |
| borders | `#2E2550` `#3A2F66` subtle `#2A2148` tertiary `#3A2F66` hairline `#241C42` |
| primary / hover / pressed / foreground | `#FF6B8F` `#FF85A3` `#E0527A` `#1A0B2E` (dark text on pink) |
| accentOrange / Mid / Deep | `#FF8A66` `#FFA27A` `#E8664A` (peach) |

Screenshot `themes/aurora/screenshot.png` shows the Blockchain Node app:
- The cards are deep violet, the primary "Stop Node" button is pink, and the selected tab underline is pink.
- The green "Online" and the blue "Edge" are **Dark's** `success`/`info`, because Aurora leaves them out.
- Sidebar app icons keep their own colours.

So a partial theme inherits Dark's saturated status colours. A reviewer should check that they still
sit well on the new background.

**Hacker** (`themes/hacker/theme.json:1-70`, author Alisher). Monochrome terminal green on black. It
sets all tokens.

| Role | Hex |
|---|---|
| backgrounds | `#050805` `#0A120A` `#081008` elevated `#0C160C` muted `#00FF4110` black `#000000` inset `#020402` button `#0F1F0F` |
| surfaces | `#0D1A0D` raised `#0A140A` hover `#143014` recessed `#050A05` contrast `#1E3D1E` |
| text ramp | `#00FF41` `#00C832` `#00B82E` `#00A028` placeholder `#0A8A2A` muted `#2E6B3A` |
| borders | `#1F5A2A` `#123A18` tertiary `#2E8B3E` subtle `#0F2E14` hairline `#00FF411F` glyph `#00FF4140` strong `#3FAF52` |
| primary / hover / pressed / soft / fg | `#00FF41` `#5CFF7F` `#00C832` `#00FF4126` `#000000` |
| success / error / warning / info / notification | `#39FF14` `#FF3B3B` `#FFD300` `#00E5FF` `#FF3B3B` |
| accents | `#00FF41` `#5CFF7F` `#00C832` burnt `#008F24` yellowSoft `#CCFF66` |
| overlays | glass `#00FF410A`/`#00FF411F`, scrim `#000000B3` |

In `themes/hacker/screenshot.png`, all text is neon green, primary buttons are green with black text,
and `info` turns the "Edge" value cyan.

There is a tension here. In his own Status audit, the equivalent "Hacker Dark" **fails** "not boring",
accessibility and eye comfort ("Green-on-black is illegible at length. Mono-hue = accessibility fail",
`status/docs/theme-audit-v1.md:31,107-109`). Treat Hacker as a fun community theme, not a model for a default.

**Catppuccin Mocha** (`themes/catppuccin-mocha/theme.json:1-70`). A port of the Catppuccin palette (MIT).

| Role | Hex |
|---|---|
| backgrounds | base `#1E1E2E` mantle `#181825` crust `#11111B` muted `#6C70861F` button `#313244` |
| surfaces | `#313244` raised `#181825` hover `#45475A` recessed `#11111B` contrast `#585B70` |
| text ramp | `#CDD6F4` `#A6ADC8` subtle `#BAC2DE` `#9399B2` placeholder `#7F849C` muted `#6C7086` |
| primary / hover / pressed / soft / fg | mauve `#CBA6F7` lavender `#B4BEFE` `#A88BE0` `#CBA6F733` `#11111B` |
| status | success `#A6E3A1` error `#F38BA8` warning `#F9E2AF` info `#89B4FA` notification `#F38BA8` |
| accents | `#CBA6F7` `#B4BEFE` deep pink `#F5C2E7` burnt `#EBA0AC` yellowSoft `#F9E2AF` |
| focus | `#B4BEFE`, scrim `#11111B80` |

**Field** (`themes/field/theme.json:1-82`, author **terricola**, a community contribution). Navy and
cyan, with violet as the accent. It is the best-structured file: grouped and complete, and it sets
`primaryBorder`.

| Role | Hex |
|---|---|
| backgrounds | `#060B15` `#0A1525` `#101D2E` elevated `#13243B` muted `#172C43` black `#020606` inset `#080F1B` |
| surfaces | `#101D2E` raised `#13243B` hover `#203850` recessed `#080F1B` contrast `#304965` |
| text ramp | `#E6F3FA` `#B7CDDE` `#A3B7CC` `#93ABC3` placeholder/muted `#879CB6` |
| primary / hover / pressed / soft / fg / border | cyan `#52D2F1` `#83E4FA` `#2AA6C9` `#52D2F126` `#060B15` `#52D2F1` |
| status | success `#4FE3C8` error `#F281A0` warning `#F2CB85` info `#7EA7FF` notification `#9A80F0` |
| accent (selection) | violet `#9A80F0` `#B8A4FF` `#8064D8` `#7259BF` |
| scrim | `#020606CC` |

`themes/field/screenshot.png` is the macOS Welcome/home page. It shows:
- "Welcome to Basecamp" with an ALPHA pill and a full-width search with a ⌘K hint.
- Two large tiles, "Discover **Applications**" and "Manage **Packages**". Each has a light word plus a
  bold word, a round icon well and a rounded card.
- A "Recently Closed" row of app icons.
- A sidebar of rounded-square icons with a bottom group (apps, packages, settings) and "0.4.0 · Portable".

**Light reference** (experiments only): **Paper Serif** (`exp/themes/paper-serif.theme.json:1-71`):
- Warm paper `#FAF7F2`, surface `#FFFDF9`, text `#1F1A15`.
- Terracotta primary `#C9512C`, `brandMark #1F1A15`.
- `"typography": {"family": "Noto Serif"}`.
- It shows that the token set works for light themes and that the font can be swapped.

**Settings → Appearance** (`themes/appearance.png`). The page shows:
- A section nav on the left: Dashboard, Apps Inspector, Module Inspector, Appearance, Package
  Repositories, Trusted Publishers.
- A card titled "Appearance" with the line "Choose a theme, or add your own theme file."
- Radio rows. Each row has a small vertical **gradient swatch** built from the theme's colours, the
  name and "by author", plus a "BUILT-IN" badge on Dark and trash icons on the others.
- The selected row has an orange outline.
- A primary "Add custom theme…" button, and below it "Docked layout (experimental)": Ctrl+Shift+L
  shows open apps side by side.

### 1.4 What a theme can and can't change

| Can (v1, shipping) | Can't (v1) |
|---|---|
| 65 colour roles (Basecamp 0.4 applies colours only, `themes/README.md:25`) | Layout, sizes, spacing, type sizes and weights (reserved) |
| Radius scale + per-step overrides (experiments build) | Fonts as files: only names of installed fonts |
| Body and mono font family names (experiments build) | Images, icons, backgrounds, gradients (v2 proposal) |
| `mode` dark/light (apps choose assets from it) | The Basecamp logo shape (only tinted by `brandMark`), **app icons** (apps own their identity) |
| | Behaviour, state logic, focus order, motion, sounds, per-app themes (`exp/docs/THEME-V2-SPEC.md:229-233, 287`) |

### 1.5 Theme v2 proposal: gradients, backgrounds, icons, component styles

Source: `exp/docs/THEME-V2-SPEC.md`. A prototype exists on branch `v2` (`exp/README.md:12-13`).

- **Principles** (`:23-35`):
  - "Slots, not free-form".
  - Everything falls back, per slot.
  - "Readability is enforced, not hoped for": contrast is checked at install and a scrim is added automatically.
  - Brand integrity: the logo is never replaceable.
  - Install-time work, cheap runtime.
- **Gradients** (`:39-85`):
  - `linear` (angle with CSS-like semantics) or `radial` (center, radius 0.1–3), 2–8 stops.
  - Five slots: `workspace`, `sidebar`, `primary`, `accent`, `header`.
  - Hover and pressed states are derived. Small items and C++ chrome use the **first stop**.
  - **Contrast is checked against every stop** (<3:1 flagged).
  - Example `primary`: `#FF6A3D → #C2185B` at 135°.
- **Backgrounds** (`:124-151`):
  - Slots `workspace` and `onboarding` take `fit` cover/contain/tile/center, `opacity`, `tint` and `tintStrength`.
  - The sidebar never takes an image: "an image behind a narrow icon column hurts legibility".
  - At install, if `text` on the image's mean luminance is below 4.5:1, tint is raised until it passes.
- **Icon packs** (`:153-198`):
  - Icons are replaced by stable name, in `tinted` style (author draws pure white; states keep working)
    or `full-color` style.
  - A strict SVG sanitiser applies.
- **Component styles** (`:242-294`). A `components` block sets per-control values: `button`
  (primary/secondary), `field`, `search`, `combo`, `listItem`, `menuItem`, `tab`, `toolButton`,
  `iconButton`, `card`.
  - Keys cover height, paddingX, radius, borderWidth, background, backgroundHover, backgroundPressed,
    text, border, borderFocus, gradient, shadow*.
  - A colour value is hex or **a palette token name**.
  - Text below 4.5:1 on its control is warned.
  - **`density`**: `compact|comfortable|touch` scales sizes by 0.85/1.0/1.2. `touch` keeps every control ≥44 px.
  - The user's choice wins over the theme's.

The example component block shows his preferred look: pill buttons (`radius: 999`, `height: 44`),
pill search, cards with `radius: 28` and a soft deep shadow (`:248-258`).

---

## 2. Experiments: shells, mobile, notifications, shell APIs

`exp/README.md:1-43` describes Basecamp 0.3.2 plus a data-only theme engine. The `v2` branch adds
gradients and component styles; the `basecamp-os-theme` branch adds the desktop shell.

### 2.1 Terms that a review should keep apart (`exp/docs/BASECAMP-OS-SPEC.md:21-27`)

| Term | Changes | Code? |
|---|---|---|
| Theme | how it looks | no, data |
| Layout | how the default shell arranges things (`sidebar`, `desktop`, later `mobile`) | yes, built in |
| Shell | the whole UI around apps, replaceable (`ui_shell` package) | yes |

### 2.2 "Basecamp OS" desktop layout (`BASECAMP-OS-SPEC.md:29-115`)

- **Overall.** Full screen with a wallpaper (default: the Basecamp tents photo from onboarding).
  Each app, plus Applications, Package Manager and Settings, opens in its own movable window.
- **Frosted glass.** Shell chrome (status bar, title bars) blurs the wallpaper under a tint. Apps keep
  their own backgrounds (`:61-62`).
- **Status bar.** 30 px, λ + "Logos Basecamp", a "Search · Ctrl K" hint and a clock (`:65-66`).
- **Spotlight.** Ctrl+K opens the welcome search in a floating panel, with Recently Closed below.
  Esc or a click outside closes it (`:68-75`).
- **Dock** (`:79-88`):
  - Bottom centre, 12 px off the edge, `backgroundSecondary` at 90 %, `borderHairline`, `radiusXlarge`.
  - Groups: system apps | installed apps.
  - 48 px icons on a 56 px pitch. Hover lifts the tile and shows the name.
  - Running-dot indicator; the front-most window's dot is wider.
- **Window chrome** (`:93-103`):
  - Title bar 36 px with circle buttons: hover `accentOrange`, **close hovers `error`**.
  - 4 px resize frame.
  - New windows open at about 70 % of the desktop (max 1280×860), each offset 32 px.
  - The active window has a `borderStrong` outline.
- **Tiling.** Equal-width columns with 10 px gaps (`:63-64`).
- **Shell packages.** A replacement `main_ui` behind a narrow `IShellHost`. It must be signed and
  warned about, because "A shell sees every app's window and every keystroke". It needs a safe mode
  (`:123-160`).
- **Shell API surface.** The shell gets a small interface (`exp/basecamp/app/interfaces/IShellHost.h:71-93`):
  - `backendObject`, `currentSectionIndex`/`setCurrentSectionIndex`.
  - `loadUiModule`, `unloadUiModule`, `setCurrentVisibleApp`, `displayNameFor`.
  - An observer with `onSectionIndexChanged`, `onPluginWindowRequested`, `onPresentAppRequested`.
  - `shell-preview` runs the real `main_ui.so` against a fixture with no Logos code
    (`exp/basecamp/shell-preview/README.md:1-60`). It is a cheap way to render shell screens for review.
- **Role apps.** The headless kit refers to a "Basecampium" shell whose role apps (Settings, home,
  search) receive a `shell` object, e.g. `shell.search('ada', {})` (`hk/SKILL.md:93,108-109,125-126`).

**Patterns worth reusing:**
- Every piece of chrome is drawn from palette tokens, so Dark is the reference and any theme still
  applies (`:12-13`).
- The close button is the only control that uses `error`.
- Spotlight is the same component as the in-page search (one search, two entry points).

### 2.3 Mobile readiness (`exp/docs/DS-MOBILE-AUDIT.md`)

This was a static audit of 53 DS controls (`:1-4`).

- **Touch targets: 44 px minimum** (iOS 44 pt / Android 48 dp). The visual size can be smaller if the
  **hit area** is ≥44 (`:205`).
  - Fails (`:209-219`): InfoButton 16, RadioButton 22, Checkbox 24, CopyButton 24, Switch 40×24,
    SpinBox 32, ComboBox 32, MenuItem 32, compact Button 32.
  - Near misses at 36–40: ItemDelegate, ToolButton, IconButton 40, TabButton 40, TextField 40.
  - Pass: default Button 44, SearchBar 54.
  - Root cause: heights are hard-coded literals, not tokens (`:231-233`).
- **Hover-only behaviour that loses function on touch** (`:235-248`):
  - Tooltips open on hover only; the fix is long-press.
  - Links are underlined only on hover; underline them always on touch.
  - Table rows open on double-click; use tap = select, long-press or an explicit action = open.
- **Fixed widths** (`:250-259`):
  - SearchBar implicit width is 400 (wider than a 360–390 px phone).
  - ConfirmationDialog is a fixed 560 px. Use `min(preferred, window.width − 2·margin)`.
  - `badgeText` 8 px is illegible; 12 px is the lower bound.
  - Titles of 256/36 need a compact step.
- **Missing primitives** (`:261-270`):
  - Window-size classes: compact <600, medium <840, expanded.
  - Adaptive nav: sidebar ↔ bottom bar or drawer.
  - Safe areas, soft-keyboard avoidance and `inputMethodHints`.
  - Long-press and context actions.
  - Density.
- **Verification widths.** Render offscreen at 390×844 and 360×800 (`:288-290`). The DS `mobile-ready-ui`
  skill and the headless kit use **390 / 700 / 1280** (`hk/SKILL.md:3`).
- **Follow-up PRs on his DS fork.** "Responsive layout: window classes, app scaffold, responsive lab"
  and "Touch targets: every control reaches 44 px" (`bcj/journeys.yaml` f-phone card, ~`:5626-5643`).

**Example failure** (`bcj/evidence/2026-12-17/kindesk/kd2-60-width390-top.png`). A third-party app,
"KinDesk", at 390 px wide:
- The button rows are clipped at the right edge ("Loc…", "Start Engin…", "Sync Now | Reconcile Catch-Up | …").
- Status lines leak internals ("Stopped · Last exit: code 0 signal 0", "Transport: shared_dir_fallback (Delivery offline)").
- A toast reads "Stop Engine finished".

This is the pattern a reviewer should catch: horizontal button rows that don't wrap or stack, and
developer state shown to users.

### 2.4 Notifications

- **Product idea**, card `f-notifications` (`bcj/journeys.yaml:5489-5503`): "Know when something
  happened, like a transfer that arrived, a sync that finished or a membership granted, and choose
  what may notify you." Things that happened belong in **Activity** and in **desktop notifications**,
  managed both in Basecamp and in the system's settings.
- **Update notices** (UX-INST-02, `bcj/rules/UX-INST-02.md:19-36`):
  - Within one start after a new version is published, show it on a screen the person already looks
    at (home, sidebar or a notification), and make the notice lead to the update.
  - Visible only in Settings counts as friction. An UPGRADE badge in Applications counts as friction (`:38-39`).
  - Privacy note: check for updates without tracking (`:55-57`).
- **Testing**: `NOTIFY=1` runs a fake `org.freedesktop.Notifications` daemon. Clicking a notification
  is done over `gdbus` (`hk/SKILL.md:134-139`).
- **Toasts**: `LogosToast` pauses auto-dismiss on hover. On touch that can't happen; tap-to-pin is an
  optional fix (`DS-MOBILE-AUDIT.md:245`).

### 2.5 App-to-app intents (shell-drawn consent)

Source: `exp/basecamp/docs/app-to-app-intents.md:1-80` and the summary in `exp/basecamp/CLAUDE.md`.

- An app requests a *capability* (`wallet.send`), never a provider.
- The user is in the loop for every cross-app dispatch, shown **only shell-drawn strings**.
- There is one dialog at a time. A second request queues rather than "repointing a chooser under the
  user's cursor" (a consent swap).
- `unavailable` merges "nothing installed" with "denied", floored at 400 ms, so apps can't enumerate
  what's installed.

The journeys show where this design falls short for users. The "Use this app?" dialog
(`bcj/evidence/2026-12-09/j10-send-ethereum/j10-lin-p2-eth-14-after-confirm.png`) reads:
- "Ethereum Wallet wants to evm.signing.approve."
- The raw ids `eth_wallet_ui` and `evm_signer_ui`.
- "Not signed: nobody vouches for it".
- Cancel / Open buttons.

His graded reason is "Each approval first shows a 'Use this app?' prompt naming a permission
(evm.signing.approve) and raw app ids" (`bcj/journeys.yaml:3424`). So a secure design still fails if
its words are developer ids.

---

## 3. Status design heritage (QML-to-vanilla)

`status/README.md:1-14`: four Status Desktop screens (Community Channel, Discover Communities, Swap,
Wallet) rebuilt in vanilla HTML/CSS. Each theme is about 130 CSS custom properties, there are 11
colour themes and 5 font schemes, and a compare mode shows two themes side by side. It was built by a
two-agent builder/auditor pipeline.

### 3.1 Token naming and compression

- **Status's semantic tokens.** Theme CSS uses the names Status QML/`tokens.json` uses (`status/src/tokens/basecamp-dark.css:6-163`):
  - Indexed ramps: `--base-color-1..5`, `--primary-color-1..3`, `--danger/warning/success-color-1..3`,
    `--mention-color-1..4`, `--pin-color-1..3`.
  - Foreground ramps: `--direct-color-1..9` (the text colour at opacity steps) and `--indirect-color-*`
    (the inverse, for text on brand).
  - `--misc-color-1..12` (identity colours).
  - Component tokens: `--app-nav-bar-bg`, `--chat-list-item-selected-bg`, `--switch-tab-*`,
    `--modal-bg`, `--toast-message-bg` …
- **His compression into 20 primitives** (`status/docs/color-system-current.md:3-44, 145-156`). 134
  semantic tokens map onto 20 primitives:
  - 7 neutrals: `surface-0..4`, `text-primary`, `text-secondary`.
  - 4 brand: `brand`, `brand-subtle`, `brand-10`, `brand-20`.
  - 5 status: success, danger, warning, mention, pin.
  - 4 overlay/shadow.
  - Plus an **opacity scale on text-primary** (100/90/80/70/40/30/10/5 %, `:46-57`) and 12
    identity/avatar colours, which he keeps separate from system colours (`:124-141`).
- **How to count colours** (`status/docs/color-counting-exploration.md:1-40`). There are four layers:
  - 134 semantic tokens: the API surface, which never changes.
  - 46–75 unique values.
  - About 30–47 base colours once alpha is stripped.
  - 15–20 core primitives.

  A requirement of "4–5 colours" means **colour families**, not tokens.
- **Status Current** primitives (`color-system-current.md:7-34`):
  - Light: surface `#FFFFFF`/`#F6F8FA`/`#EEF2F5`, text `#000`/`#939BA1`, brand `#4360DF`.
  - Dark: `#2C2C2C`/`#252525`/`#373737`, text `#FFF`/`#909090`, brand `#88B0FF`.
  - Status: danger `#FF2D55`/`#FF5C7B`, success `#4EBC60`/`#60C370`, warning `#F6793C`,
    mention `#0DA4C9`/`#7BE5FF`, pin `#FE8F59`.

### 3.2 Font schemes (`status/src/tokens/fonts.css:1-36`)

These are applied with `[data-fonts]` on `<html>`. "All fonts chosen for similar x-height to Inter to
prevent layout shifts."
- **Default**: Inter + Roboto Mono.
- **System**: system-ui stack.
- **Plex**: IBM Plex Sans/Mono ("technical but friendly").
- **JetBrains**: mono everywhere.
- **Editorial**: Source Serif 4 + Roboto Mono.
- **Terminal**: JetBrains/Fira mono.

The same idea reappears in Basecamp as `typography.family`/`monoFamily` and the Paper Serif theme.

### 3.3 Design direction he adopted (`status/docs/skills/design-direction.md:1-48`, from the Status brand PDF)

This underlies his taste and applies equally to Logos privacy apps.

- **Look.** Restrained, utility-first; a monochrome or low-chroma palette; high contrast with generous
  spacing; type hierarchy that "reads like documentation, not advertising".
- **Materials.** "Honest materials": flat surfaces, minimal gradients, crisp dividers, clear affordances.
- **Type.** Inter with **monospace for labels, addresses, amounts**, "anywhere precision matters"
  (`:14-17`). Basecamp follows this: hashes, peer IDs and member ids are set in mono in the Blockchain
  and Chat screenshots.
- **Honest states.** Show prices, terms and implications. "Empty states explain, not sell" (`:23-25`).
- **Humane dark mode.** Use warm darks (`#1A1A18`, not `#2C2C2C`) and off-white text (`#F0EEEB`, not
  pure white). Use an off-white, not `#FFFFFF`, for light backgrounds (`:40-45`).
- **One-line rationale.** "calm, utilitarian design to communicate privacy, control, and seriousness …
  trading shiny persuasion for trustworthy, legible tools" (`:47-48`).

### 3.4 Theme audit rubric (`status/docs/theme-audit-v1.md:5-16`)

Each theme is scored PASS/WEAK/FAIL on eight requirements:
1. Simple (4–5 colour families).
2. Privacy-app inspiration.
3. Legibility (WCAG AA 4.5:1).
4. Plain but not boring.
5. Sovereignty/trust (calm, not playful).
6. **Side-viewer protection** (darker is better).
7. Colour-blind safe (no red/green-only distinctions; danger vs success).
8. Eye comfort (no pure-white backgrounds, no neon).

Concrete fixes he made (`:103-151`):
- Solarized secondary text `#586E75` on `#002B36` was about 3.7:1, so he lightened it to `#7B8F97`.
- Current Light `#FFFFFF` became `#FAFBFC`.
- Dracula's purple accent became blue `#8BA4F8` to separate it from danger.
- Hacker's green-on-black became grey text with a blue accent.
- Logos Light went from 75 colours to 67.

He referenced **Basecamp Dark as passing every requirement** ("Neutral, professional, comfortable", `:32`).

### 3.5 Builder/auditor discipline (`status/docs/audit/AUDITOR.md`)

These are fidelity rules a reviewer can reuse when comparing an implementation with its design source.
- The target is "1:1 … No guesses, no approximations" (`:7-9`).
- Every colour is a `var(--token)`; no hard-coded hex. Check every state: normal, hover, active,
  pinned, mentioned, disabled (`:104-107`).
- Icons come from the real icon set, never hand-drawn, with `currentColor` fills (`:109-112`).
- **Known anti-patterns** (`:134-144`):
  - "for simplicity" shortcuts.
  - Hand-drawn SVGs.
  - Guessed dimensions.
  - Selective discipline.
  - Partial builds.
  - Reading the layout while ignoring `Loader` children.
  - "Mental model bias — building from 'what apps look like' instead of source".
- EXCLUDE justifications are only valid if the element isn't visible in this state. "for simplicity"
  is invalid (`:70-73`).

---

## 4. bc-journeys: the methodology

Live board: https://xalisher.github.io/bc-journeys/ (`bcj/README.md:1-12`).

### 4.1 Model

- **Journey → steps → components → six checks** (`bcj/journeys.yaml:1-31`).
- **Stages** (`:33-43`): Install, First launch, Find apps, Use an app, Run the network, Move value,
  Store data, Publish an app, Keys and signing, Build an app.
- **Two tracks**: users (root j0 Install Basecamp) and builders (root j8 Build for Basecamp) (`:88-91`).
- **Personas** (`:98-114`, status `proto`):
  - Explorer builder; builder choosing a platform.
  - Private finance user; node operator who prefers a UI.
  - Circle/local community member; evaluator.
  - Logos contributor.
- **Lifecycle** (`:118-126`): first-time, activation, regular-use, extending, upgrading, recovering, leaving.
- **Today vs Future** (`README.md:14-24`). Future cards have a stage (idea/prototype/proposed/shipped),
  a one-line `value`, a `why`, `links` and "how to help".
- **Branches** (`README.md:110-112`) leave at a question. They either `rejoin`, `end: "<where the
  person is stuck>"` or reach `done`.
- **Platforms.** Linux/macOS/Windows are checked separately (per-OS `os:` blocks). Android/iOS show
  "Not available", never "Blocked" (`README.md:36-55`).
- **Launch-critical** journeys (6, proposed) feed the one-page **Brief**: readiness per platform,
  trend, top fixes, what changed, open decisions (`README.md:203-218`).

### 4.2 The six checks (`bcj/README.md:57-70`)

| Check | Passes when |
|---|---|
| **findable** | a new user reaches it from a fresh Basecamp, without pasting a URL |
| **installs** | installs from the default catalog, dependencies resolve, in reasonable time |
| **works** | the outcome actually happens |
| **understandable** | states and errors say what happened and what to do, in user terms |
| **documented** | the docs match what shipped |
| **leads-on** | the next step of the journey is reachable from here |

Values are `pass`, `friction` ("works, but costs the user"), `block` ("can't continue") and `unchecked`.
The step's status is its worst value. Every friction or block check must carry an **ask** (an issue or
PR, listing the checks it would turn green), a **reason**, or both. A reason is one plain sentence of at
most 140 characters, with no em dashes, saying "what a person hits" (`README.md:119-135`). Lint flags
open issues whose checks all pass and closed issues whose checks still fail (`:137-144`).

### 4.3 Format of a journey (example: j1 "Chat with someone", `bcj/journeys.yaml:700-860`)

```yaml
- id: j1-first-chat
  personas: [community-member]
  lifecycle: activation
  name: "Chat with someone"
  launch_critical: true
  checked_on: [linux]
  apps: [chat_ui]
  value: "Talk privately with someone, with no account, no tokens and no company in the middle."
  why: >- ...
  branches:
    "If the free membership fails": {from: rln-membership, question: "Free membership granted?",
                                      end: "Can't send: no way to fund it in the UI", why: ...}
  steps:
    - id: rln-membership
      stage: network
      name: Get a messaging membership (RLN, automatic)
      components: [rln, delivery]
      version: "0.4.1"
      checked: 2026-12-08
      checks: {findable: pass, installs: pass, works: friction, understandable: friction, documented: friction, leads-on: pass}
      reasons:
        understandable: "Basecamp shows nothing while the membership is on its way."
      notes: "..."
      evidence: [evidence/...png]
      asks: [{url: ".../issues/193", label: "...", checks: [works, understandable]}]
      os: {macos: {version, checked, checks, reasons, notes, evidence, asks}}
```

### 4.4 Scenario layer: how a check is judged (`bcj/scenarios/README.md:17-54`)

- **Journey file** (`_journey.md`). A lightweight Cockburn use case: a **job story** goal, the
  persona, a trigger, a **success guarantee**, a **minimal guarantee** ("whatever fails, the system is
  left as it was"), the main path and numbered extensions (`bcj/scenarios/j0-install-basecamp/_journey.md:1-60`).
- **Step card** (example `bcj/scenarios/j1-first-chat/first-message.md:13-55`):
  - A task card "in the person's words that **never names a button**".
  - A **stop rule** ("5 minutes or 3 dead ends").
  - Given / main path as intent / extensions / variants / coverage matrix.
  - Pass/friction/block per check.
  - The rules it cites and the evidence to capture.
- **Stop rule.** First play it as a newcomer, with no docs or source. If the person only gets through
  with the guide, `findable` is at least friction. If they don't get through even with the guide,
  it's a block (`:35-36`).
- **Three clocks** (`:36-42`):
  - *Effort* counts toward the stop rule.
  - *Wait* has an expected time and a ceiling. Past the ceiling = works friction. **No progress shown
    = understandable friction.** Never finishing = block.
  - *Calendar* time pauses the run.
- **Cognitive walkthrough** for each action (`:43-45`):
  - Q1: will they try to do it? (A "no" goes against the previous step's leads-on.)
  - Q2: will they notice how? (findable)
  - Q3: will they link it to their goal? (understandable)
  - Q4: will they see that it worked? (understandable, leads-on)
- **Grounding.** Every variant comes from a recorded run or from public docs. Agents draft and Alisher
  reviews once; only reviewed scenarios count (`:50-54`).
- **Severity.** Nielsen 1–2 → friction; 3–4 → block. "A cosmetic problem is a note on a pass" (`:31-32, 62`).
- **Run records.** `bcj/runs/README.md:1-60` holds the exact build, environment (e.g. "Xvfb
  1280x800"), tester kind (agent or person), result (`completed|completed-with-docs|completed-with-workaround|failed`),
  minutes and dead ends. "Anything not recorded is written `not recorded`. Never fill a version, hash
  or time from memory."

### 4.5 The ten UX rules (`bcj/rules/`, all reviewed by alisher 2026-12-09)

Each rule file has front matter (id, area, level, checks, `on_fail`, sources) followed by Rule / Why /
Applies to / How to test / Passes / Fails / Not applicable / Not to be confused with. The rules are
WCAG-style: one testable sentence each.

| ID | Rule (one sentence) | Checks |
|---|---|---|
| UX-ERR-01 | A refusal says what happened and what to do, in plain words (`UX-ERR-01.md:22-25`) | understandable |
| UX-ERR-02 | A message names the real cause; it doesn't blame the connection when something else failed (`UX-ERR-02.md:21-24`) | understandable |
| UX-FLOW-01 | Each step ends by showing the next one, without sending people to a guide (`UX-FLOW-01.md:20-22`) | leads-on, findable |
| UX-NAV-01 | A button or link leads straight to what it names, nothing else to choose on the way (`UX-NAV-01.md:20-22`) | findable, understandable |
| UX-STAT-01 | Within 1 s something responds; waits >10 s show progress; the result opens in front (`UX-STAT-01.md:23-26`) | works, understandable |
| UX-WORD-01 | Names are plain and the same everywhere (no aarch64/unsigned/Portable/host) (`UX-WORD-01.md:21-23`) | understandable |
| UX-INST-01 | Basecamp arrives and opens like the system's other apps; launcher lists it by name with icon (`UX-INST-01.md:22-25`) | installs, works, findable |
| UX-INST-02 | Basecamp says when an update exists, where people already look (`UX-INST-02.md:19-21`) | findable…leads-on |
| UX-INST-03 | An upgrade names what it replaces, keeps the rest, and fails safe (`UX-INST-03.md:20-23`) | installs, works, understandable |
| UX-DOC-01 | The guide matches what shipped and covers each route (install, upgrade, reopen) (`UX-DOC-01.md:20-23`) | documented |

### 4.6 Common UX failures he found in Basecamp apps

There are 670 graded reasons in `bcj/journeys.yaml`. Below they are grouped into failure patterns, each
with concrete examples and line numbers. These are the patterns a reviewer should look for in a new design.

**A. Silent states: the UI says "fine" while it isn't**
- Chat keeps showing "Online" while messages silently fail to send (`journeys.yaml:793`).
- A dropped message shows a tick like a sent one, and sent messages never get a second tick
  (`:931`, `:961`).
  - Screenshot `bcj/evidence/2026-12-09/j1-first-chat/j1-lin-b17-bob-reply-looks-sent-without-membership.png`:
    Bob's orange bubble "Reply from Bob (no membership yet)" shows a single ✓ and 4:10 PM, while the
    footer says green "Online · logos.test". Nothing distinguishes it from a delivered message.
- "Basecamp shows nothing while the membership is on its way" (`:766`). His rule here is "invisible
  when it works; when it doesn't, say what failed and what to do" (`decisions.yaml:34-38`).
- Red "subscribe failed: node is not started" appears next to green "Connected · 9 peers" (`:4232`).
- A wallet reads "Syncing 1 / 1 (100%)" at height 1 with no peers (`:4662`). "Payments found through
  your node" appears while Activity is empty (`:4416`).
- A balance stays 0 until a restart, and there is no refresh (`:3319`).

**B. Raw developer language and ids shown to users** (UX-WORD-01)
- "Use this app?" names `evm.signing.approve`, `eth_wallet_ui` and `evm_signer_ui` (`:3424`, `:3890`, `:4449`).
- An install offer reads "chat_ui can handle this" (the package name, not the action) (`:2405`).
- "Couldn't Load App … The shared library was not found." (`:2386`, `:2531`).
  - Screenshot `bcj/evidence/2026-12-09/link/j7-win-06-couldnt-load-storage.png`: a red-icon modal,
    "'storage_ui' failed to load. Details:" with the text in a read-only field, and only OK.
- Other jargon:
  - "Nonce: 0" in a send review (`:3405`).
  - "CUSTODIAN" badges and derivation paths `m/44'/60'/0'/0` (`:3283`, `:3592`).
  - Peers and rates shown as `-1` (`:4632`).
  - "Delivery error: delivery_module.start failed … get_registry_bounds failed (empty reply)" (`:1034`).
  - "Invalid cross-device link" (`:1587`).
  - Raw program errors: "get_account failed: Parse error …" (`:4219`).
- An app description written as developer text ("Passwords and keys cross as SLOT arguments", `:4830`).
- The Signer shows call data as raw hex (`:3880`).
- App and backend share one name, told apart only by "core" vs "ui_qml" (`:2176`).

**C. Wrong cause or wrong count** (UX-ERR-02)
- "Couldn't reach the repositories … Check your connection" on a working network; the real cause was
  certificate curl error 60 (`rules/UX-ERR-02.md:44`).
- "Required Packages 0 / 2" with both installed (`:667`; `0 / 5` at `:3482`).
  - Screenshot `bcj/evidence/2026-12-14/j0-linux/j0-lin-38-042-details-required-0-of-2.png`:
    Applications › Installed › Token Lists. The Details panel says "Signed by Logos" and "Required
    Packages 0 / 2", while the listed package carries a green ✓ and an UPGRADE badge.
- "Ready to Claim" counts vouchers on one tab and tickets on another (19 vs 0) (`:1096`).
- A deposit is promised "after finality, about 10 hours" but arrives in about 8 minutes (`:1150`, `:1288`).
- The size shown drops from 130.7 MB to 14.8 MB after install (`:3500`).
- Logos-signed packages read "signed by a publisher you don't trust yet" or "Not signed: nobody vouches
  for it" mid-upgrade (`:635`, `:680`, `:692`).

**D. Dead ends: no next step** (UX-FLOW-01, leads-on)
- After the download, the site page stays unchanged (`:203`, `:226`).
- "Missing Dependencies" names the modules but offers only OK, with no install (`:3061`).
- There is no "Message again" after a failure (`:1024`).
- An approval leaves the person in Signer, and they have to return to the wallet themselves (`:3434`, `:4459`).
- "Change network settings" lands in Applications, not back where the person started (`:3321`).
- A link click before install is lost, and nothing says to click it again (`:2362-2376`).
- A refused deep link brings Basecamp to the front and shows nothing (`:2710`).
- Removing a repository leaves its apps as "?" tiles with an Install badge, and offers no way to remove
  them together (`:2190-2192`).

**E. Things that are hard to find, or hidden in odd places** (findable)
- The home screen says only "Welcome to Basecamp", with nothing about what Basecamp is for or which
  tile to start with (`:404`).
  - The Field theme screenshot shows exactly this screen: two tiles, a search bar, Recently Closed.
- Nothing on the home screen points at Chat (`:753`).
- A DM needs a 64-character address obtained outside Basecamp. There is no directory, invite link,
  QR code or address book (`:864-865`).
- The only way to a request is an **unlabeled grid icon** at the top right (`:5031`).
- "Set up card" is only under Administration, while Keycard opens on Wallets (`:3551`).
- Signet or your own node is only under "Customise" in a dialog titled "Connect to mainnet" (`:4360`, `:4414`).
- Testnet is a small picker at the top right while the wallet opens on mainnet (`:4850`).
- The seed isn't shown at creation; the person is told to find it later in Settings (`:4690`).
- An update is visible only as an UPGRADE badge in a list (`:666`, `:679`, `:2174`).

**F. Labels that don't say what they do** (UX-NAV-01)
- "Let's go" quietly picks GitHub + Logos Storage **and starts a storage node** (`:368`).
  - Screenshot `bcj/evidence/2026-12-09/j0-onboarding/j0-lin-welcome.png`: a full-bleed photo of
    lit orange tents under a mountain at night, λ logo, "Welcome to Basecamp," ("it'll only take a
    moment"), a primary orange "Let's go" pill and a dark "Advanced setup" pill. Nothing explains
    what either does.
- The mining button says **Fund**, not Start mining, and pressing it starts mining (`:1082`).
- Install Basecamp opens another page with its own Install button, or GitHub (`rules/UX-NAV-01.md:45-47`).
- "Checksums and signatures" leads to no signatures (`:47`).
- Edge's default is Cancel and SmartScreen's main button is Delete (`:225`, `:2263`).

**G. Missing progress, waits that look broken** (UX-STAT-01)
- A first start on Windows shows no window for 1–4 minutes, then opens behind the browser (`rules/UX-STAT-01.md:46`).
- Proof generation took about 17 minutes behind one spinner, with no estimate (`:1368`).
- "Looking for peers..." at 0 bytes forever, with no error (`:1669`).
- "Fetching..." for 6 minutes, then a raw failure (`:1682`).
- "Syncing with the chain" for an hour after the node caught up (`:1062`).
- Applications says "No apps in your repositories" for over a minute until Reload (`:1060`). On
  Windows, "?" tiles appear before names load (`:395-425` notes).
  - Screenshot `bcj/evidence/2026-12-15/final042-mac/final042-mac-15-fresh-chat-downloading-couldnt-check.png`
    shows a good pattern alongside a bad one. Good: per-package QUEUED chips, a 6.9 / 49.2 MB inline
    progress chip and a 49 % progress ring on the Chat tile. Bad: "⚠ Couldn't check who signed it"
    under Chat, and the "Required Packages 0 / 6" count.

**H. Offering what can't work on this platform or in this state**
- Discover lists apps with no Windows build; Chat downloads for minutes, then fails (`:423`, `:1935`, `:1948`).
- Install is offered for a package that can't install here, and the error names a platform list
  instead of "not available for Windows" (`:1948`).
- "Node unreachable" appears before the user has chosen anything (`:4577`).
  - Screenshot `bcj/evidence/2026-12-09/j16-send-monero/j16-mac-01-monero-open.png`: Monero opens
    with "node unreachable" top right, a "Set up Node for stagenet" banner, disabled Create / Restore
    buttons and "No wallets on stagenet yet". It is technically honest, but the first screen is an error.
- Send defaults to Hoodi, where the account has nothing; the funded Sepolia must be picked by hand (`:3385`).
- Nothing warns that the next wrong PIN blocks the card ("1 tries left") (`:3669`).

**I. Trust and security prompts that train people to click through**
- "Install anyway" on official apps, because packages are unsigned. It is graded friction and called
  temporary (`decisions.yaml:49-58`).
  - Screenshot `bcj/evidence/2026-12-17/drop-lgx/f4-06-dropped-lgx-confirm-1280x800.png`: "Install
    Package?" with "Requested by Package Manager, which ships with Logos.", "Install 'contacts_test_ui'
    v0.1.0, which isn't signed. Its dependencies could not be determined …", a warning box "Not
    everything here is from a publisher you trust" and **"Install anyway" as the primary orange button**.
- Adding a repository shows no owner or signer and asks for no confirmation (`:2091`).
- "Something here changes who signed it" appears when Storage swaps a Logos-signed module (`:2585`).
- A rule he states: "Every step other apps don't need … is a place where a newcomer stops, or learns to
  click through security warnings" (`rules/UX-INST-01.md:27-29`).

**J. Naming drift across places** (UX-WORD-01)
- "LogosBasecamp" without a space in Finder and the Dock (`:493`).
- An installed copy says "Portable" (`:347`). This is visible in **every** screenshot's sidebar footer
  ("0.4.2 · Portable").
- Setup says "Settings → Repositories" while Settings says "Package Repositories" (`:444`).
- Uniswap is listed under Wallet while the Amm category holds only the DEX (`:3777`).

**K. Visual and legibility bugs** (rarer; he files them as notes or as understandable friction)
- The guide's sample view sets its title in white on a white window, so it is invisible, and other
  labels are faint (`:3037`).

### 4.7 How he judges an app (synthesis)

1. **Start from a person's goal**, written as a job story and a task card that never names a button.
   Play it as a newcomer first (no docs, no source), with a stop rule.
2. **Grade each step on six checks.** The app is as good as its worst step, and a friction anywhere
   makes the step yellow.
3. **"Understandable" has a method**, not taste: the four walkthrough questions, and the ERR/WORD/STAT rules.
4. **Look past the happy path.** Branches cover failure (membership fails, catalog unreachable), and a
   minimal guarantee says what must stay intact when things fail.
5. **Judge by what happened**, not by the spec. Record times and versions, and never fill from memory.
6. **Each problem gets one plain sentence plus an issue that would fix it**, and blame goes to no team.
   Then **prototype the fix** on a fork (mining plan, onboarding pages, after-download modal, themes, touch targets).

His own mining-plan prototype (`bcj/evidence/2026-12-02/mining-plan-1280.png`) shows the house style
applied:
- An info banner: "Start the node from the Node tab".
- A section title with a one-line grey explainer: "Mining searches for tickets; unclaimed tickets expire".
- Three stat cards, each with an (i), showing "—" when unknown rather than a fake 0.
- A "Mining plan" toggle whose live state text sits beside it ("Waiting for the node to start.").
- A plain-language slider, "Mine until I hold 0.50 % of the stake = 126 TestToken". It states what is
  unknown ("Not enough mining in the last 7 days to estimate how long this takes") and where a number
  comes from ("Amounts use the genesis stake … until the node reports the live total").
- A "When: Only between 22:00 to 07:00" schedule; Auto-claim; Manual claim ("Pays the tickets mined so
  far into the account you pick").

---

## 5. Headless kit: capturing Basecamp screens for review

Sources: `hk/README.md`, `hk/SKILL.md` (a Claude Code skill named `headless-basecamp-ui`) and `hk/GUIDE.md`.
Do not run these here; this section records the documented approach.

### 5.1 Prerequisites (`hk/README.md:22-40`)

- Linux with `sway` (headless), `grim`, `ffmpeg`, `node`, `python3` and `fc-match`.
- **A Basecamp build with the QML inspector.** The release AppImage can't be driven:
  `nix build "path:<logos-basecamp>#bin-bundle-dir-inspector" -o <dir>/res-bundle`.
- The inspector JS client: `nix build "path:<logos-basecamp>#logos-qt-mcp" -o <dir>/result-mcp`, then
  `export LOGOS_INSPECTOR_FRAMEWORK=<dir>/result-mcp/test-framework/framework.mjs`.
- `HEADLESS_ROOT=<scratch dir>`. Defaults can go in `~/.config/basecamp-headless-kit/env`.
- The inspector also exposes MCP tools on localhost:3768 by default: `qml_find_and_click`,
  `qml_list_interactive`, `qml_screenshot`, … (`exp/basecamp/CLAUDE.md`, "QML Inspector (MCP)").

### 5.2 Screenshot recipe (`hk/README.md:44-52`, `hk/SKILL.md:43-58`)

```bash
S=<kit>/scripts
export RUN=review1 PORT=3780 QML_INSPECTOR_PORT=3780 BIN=$HEADLESS_ROOT/res-bundle/bin/LogosBasecamp
export PROFILE=<a Basecamp user dir with the modules/plugins you want>   # copied fresh each start
$S/bc-run.sh start                       # isolated Basecamp on a private headless sway (sway-up.sh is reused)
$S/resize.sh $RUN 1280 800               # desktop; also 700 x ... (tablet) and 390 844 (phone)
node $S/ui.mjs list                      # objectNames you can click
node $S/ui.mjs "eval:backend.loadUiModule('lez_wallet_ui')" wait:5000 shot:app.png   # open a sideloaded app
node $S/ui.mjs obj:newTab.sys:settings wait:2000 shot:settings-390.png
node $S/app-audit.mjs 390 844 settings.sectionsCompact   # overflow past right edge + tap targets < 44
python3 $S/montage.py out.png a.png b.png              # side by side at real relative widths
$S/bc-run.sh stop
```

Then **Read the PNGs**: "A report with empty lists is not a look" (`hk/SKILL.md:58`).

`ui.mjs` step vocabulary (`hk/SKILL.md:20`):

| Step | Use |
|---|---|
| `list` | list objectNames |
| `obj:<name>` | click |
| `props:<name>` | read properties |
| `eval:<js>` | JS in the first engine |
| `on:<name>::<js>` | JS in that object's engine, one expression; use an IIFE for more |
| `keys:<text>` | type text |
| `typefile:<name>:<file>` | type a secret from a file |
| `touch:<name>:<ms>` | real touch, long-press |
| `xy:x,y` | click at coordinates |
| `shot:<png>` | screenshot |
| `wait:<ms>` | wait |

`app-audit.mjs` (`hk/scripts/app-audit.mjs:1-50`) walks the visible tree under a root and reports two lists:
- `overflow`: items whose x+w is past W.
- `smallTargets`: tappable items under 44×44, with name, size and position, in scene coordinates.

### 5.3 Rules that matter for a reviewer capturing screens (`hk/SKILL.md:60-139`)

- **Isolation.** Use one `RUN` + `PORT` per agent. Never use `pkill -f` with a pattern that appears in
  your own command line. Never touch the user's display or profile.
- **Render with Wayland/sway, not `QT_QPA_PLATFORM=offscreen`.** Offscreen draws every `LogosIcon` blank
  because icons are tinted through `MultiEffect`. On macOS, `OFFSCREEN=1` works for clicks and audits
  but not for anything about how icons look (`hk/README.md:132`).
- **Click by `objectName`, never by visible text.** A text match can silently hit another item.
- **Hosted apps** (Package Manager, `ui_qml` apps) **run in their own QML engine with their own
  `Theme`**. `eval:` reaches only the first engine; use `on:<objectName>::<js>`. Set density inside the
  right engine: `on:<name>::Theme.setDensity("touch")`.
- **Sideloaded apps open with `eval:backend.loadUiModule('<name>')`.** `backend.openApp` goes through the
  catalog and does nothing for them.
- **"Visible" means on screen**: the window is shown and the item's centre is inside every clipping
  parent. Use `scrollto` for rows below the fold (`hk/README.md:158-160`).
- **Collect QML errors**:
  `grep -E "Failed to (compile|load)|\.qml:[0-9]+.*(Error|TypeError|ReferenceError)|unavailable" $HEADLESS_ROOT/headless-ui-runs/$RUN/run.log`.
- **State leaks.** QML `LocalStorage` is not isolated by `--user-dir` (`:103-107`). Keep a base profile
  and copy it per run (`:115-117`).
- **Nix cache.** A cached build can hide your edit: run `git add -A`, build with `--no-eval-cache`, then
  check the out path changed (`:112-113, 122-124`).
- **Freeze triage.** When inspector calls time out, about 90 % CPU means a binding loop across a width
  threshold, and about 0 % means a modal or a deadlock (`:128-132`).
- **Done means** the screenshots were looked at, the audit is clean or each finding is explained, the
  run is stopped, and a "please try" list is written for what only a human can judge: real touch,
  GNOME focus, look and feel (`:340-343`).

### 5.4 Scripted journeys and films

- **`journey.mjs`** plays one command per line and checks outcomes (`hk/README.md:134-156`; example
  `hk/examples/journeys/onboarding-quick.journey`).
  - Commands: `step`, `click`, `expectvisible`, `expectgone`, `expecteval`, `shot`, `resize`.
  - The first failure saves `<journey>.FAIL.png`.
  - "Every action is followed by a check that would fail if the action did nothing; wait for outcomes,
    not fixed sleeps."
- **Films**: `demo.sh <script.demo> <name>` produces `<name>.final.mp4` with a gliding cursor, tap
  rings, captions and an offline Kokoro voice (`hk/SKILL.md:141-175`).
- **His review rules for films** (`hk/SKILL.md:176-243`, `hk/GUIDE.md:38-51`):
  - Open with the PR and the real build.
  - Captions are signposts and narration is speech; don't repeat words between them.
  - Show each behaviour once and cut the waits.
  - Never put a real secret in a script.
  - Check a contact sheet against the narration.
  - "Each caption ends with its shot".
  - "**Never fake speed or state**".
  - "Say what you saw, not what was promised".
  - "**Film it before calling it done**": four films found five bugs the tests missed, including a raw
    "Insufficient funds", base units shown in the Explorer and a button with no feedback.
  - **Every frame passes the acceptance check**: `state-strip.sh` crops a status chip once per second.
    A 16-frame contact sheet missed an 11 s red "Not connected" chip in the Monero film (`hk/GUIDE.md:46-51`).

---

## 6. Review heuristics distilled (for the reviewer agent)

Cite the source rule or ID in a review when one applies. Grade each finding as **pass / friction /
block** with a one-sentence reason (≤140 characters, plain words, says what the person hits), and attach
the screenshot.

### 6.1 Flow and outcome

1. **Write the person's goal as a job story, then walk it as a newcomer** who has no docs and has never
   seen the button names. Apply a stop rule (e.g. 5 min or 3 dead ends) (`scenarios/README.md:35-36`).
2. **Each finished step shows the next one** on the same screen. Approvals return the person to where
   they came from. Errors offer the action that fixes them (UX-FLOW-01).
3. **Every action-named control does exactly that action**, with no intermediate page or second button
   of the same name. "Fund" must not start mining (UX-NAV-01; `journeys.yaml:1082`).
4. **Check the failure branch, not just the happy path.** What does the screen say when the network,
   membership, catalog or signer fails? Is the earlier state kept (minimal guarantee)?
5. **Nothing the first screen offers should fail on this platform or in this state.** Hide or explain
   apps with no build, and don't open on an error before the person has chosen anything (`:423`, `:4577`).

### 6.2 State and feedback

6. **There are no "green while broken" states.** A status chip, tick or "Online" must reflect the real
   state. Sent, delivered and failed must look different (`:793`, `:931`).
7. **Anything over 1 s responds visibly. Anything over 10 s shows progress, and an estimate where known.**
   Stuck states ("Looking for peers… 0 bytes") must time out into an error (UX-STAT-01).
8. **Use "—" or "unknown" for unknown values, never a fake 0 or 100 %.** Say where a number comes from
   (mining-plan screenshot; `:4662`).
9. **Counts and totals agree across tabs and match reality** ("Required 0 / 2" with both installed is a
   bug, `:667`; UX-ERR-02).
10. **Background events surface where people look**: home, sidebar, Activity or a notification. Updates
    must not appear only as a badge inside a list (UX-INST-02).

### 6.3 Words

11. **No developer ids in user-facing text.** No package names (`chat_ui`), capability ids
    (`evm.signing.approve`), `-1`, `Nonce`, raw hex, derivation paths or exception strings, unless shown
    behind "Details" (UX-WORD-01; `:3424`, `:2531`).
12. **Error messages state the real cause and one next action that works** (UX-ERR-01/02). "Check your
    connection" is wrong when the connection is fine.
13. **The same thing has the same name everywhere** (Settings section names, app names, "Portable" vs
    installed).
14. **Copy should read like documentation, not advertising.** Use plain sentences, put terms, costs and
    waits up front, and make empty states explain rather than sell (`status/docs/skills/design-direction.md:8-25`).
    Avoid em dashes and keep sentences short (his own house style).

### 6.4 Trust and safety

15. **A security or consent prompt names the action in user terms and who is asking.** The safe choice
    must not be the de-emphasised one by accident. Flag "Install anyway" as the primary button and
    flag trust warnings on first-party content, because these train click-through (`decisions.yaml:49-58`;
    `UX-INST-01.md:27-29`).
16. **Dialogs that cross app boundaries show shell-drawn text only.** Queue them; don't swap them under
    the cursor (`exp/basecamp/docs/app-to-app-intents.md`).
17. **Secrets and irreversible actions**: show the seed at creation, warn before the last PIN attempt, and
    show the fee amount and time before review (`:4690`, `:3669`, `:4758`).

### 6.5 Visual language and theming (Basecamp)

18. **Use theme tokens only, as roles.** There must be no hard-coded hex in an app, and every colour must
    survive Aurora, Hacker, Catppuccin, Field and Paper Serif (light). Test at least Dark plus one light
    and one high-chroma theme. Hard-coded colours show up as islands that don't change with the theme.
19. **Contrast thresholds**:
    - `text`/`background` ≥4.5:1.
    - `primary`/`background` ≥3:1.
    - `primaryForeground` on `primary` and `accentForeground` on `accentOrange` must be legible.
    - Over gradients or images, check every stop and the image luminance (`theming/README.md:133,166-169`;
      `THEME-V2-SPEC.md:73-75,145-147`).
20. **Use status colours only for status**, and pull them from the theme (`success`, `error`,
    `warning`, `info`). Don't rely on red vs green alone; colour-blind users need shape or text too
    (`status/docs/theme-audit-v1.md:15`).
21. **The Logos look**:
    - Calm, low-chroma neutral layers with one warm accent; Dark uses `#ED7B58` on `#171717`/`#262626`.
    - Flat surfaces with crisp hairlines and rounded cards.
    - Page title plus a one-line grey subtitle ("Install and manage applications.").
    - Section titles with short grey explainers, and stat cards with an (i).
    - **Monospace for addresses, hashes, amounts and ids.**
    - Pills for primary actions.
    - Gradients and photos are minimal and decorative only: onboarding backdrop, wallpaper.
22. **The brand mark and app icons are not restyled.** Apps own their icons, and the Basecamp λ only
    takes `brandMark` (`THEME-V2-SPEC.md:31-32, 164-165`).
23. **Shapes that carry meaning keep it.** Radios and spinners stay round, and only the close control
    uses `error` on hover.
24. **A hidden theme state is a bug**: apps in another process re-theme only after a restart, so check
    for mixed-theme screens.

### 6.6 Responsive and touch

25. **Check at 390, 700 and 1280 px wide.** Flag anything past the right edge, and button rows that don't
    wrap or stack (KinDesk at 390, `bcj/evidence/2026-12-17/kindesk/kd2-60-width390-top.png`).
    Run `app-audit.mjs`.
26. **Hit areas are ≥44 px.** The worst offenders are info (16), radio (22), checkbox and copy (24),
    and switch (24 high) (`DS-MOBILE-AUDIT.md:209-219`).
27. **Nothing depends on hover or double-click.** Tooltips need a long-press path, links need a visible
    underline, and rows need an explicit open action.
28. **Dialogs use `min(preferred, width − 2·margin)`.** Nothing should be wider than 360–390 px by
    default (search bar 400, dialog 560). Badge text is never under 12 px on a phone.

### 6.7 Evidence discipline (how to write the review)

29. **Look at every screenshot you cite**, and describe what is on it. An empty audit list is not a look.
30. **State the build, version and platform for every finding.** Don't generalise one OS's run to all
    three (`checked_on`).
31. **Each finding gets** a check (findable/installs/works/understandable/documented/leads-on), a grade,
    a one-sentence reason, the evidence, and the issue or proposed fix. Name components and repos,
    never people or teams.
32. **Prefer a concrete proposal**, a mock or a prototype, over a complaint. This is his loop:
    observe, grade, file, prototype on a fork, recheck on the next release.
