# Logos Design System (Qt/QML): reference for design review

> Snapshot as of 2026-12-17 (logos-design-system @ 2026-12-16). Paths are `<org>/<repo>/<path>:<line>` in the
> named GitHub repos; line numbers drift, so re-check before quoting one as current.

Source: `logos-co/logos-design-system` (all paths below are relative to it).
Modules: `Logos.Theme` (tokens), `Logos.Controls` (components), `Logos.Layouts` (page skeletons), `Logos.Icons`.
Origin of values: "Based on Basecamp MVP v.1 Figma design" (`src/qml/Logos/Theme/ColorPalette.qml:4`).

Basics, in one paragraph: **dark-only, charcoal-on-near-black UI with one warm orange/coral accent.**
It uses Public Sans with a small type scale (12px controls, 14px body). Controls are pill-ish (button radius 16) or softly rounded (4–8).
Surfaces are separated by 1px greyish hairlines rather than shadows. Focus/hover outlines are a
translucent orange ring. The primary action is a filled coral button. Everything else is a dark, outlined,
low-contrast "secondary" surface. Layout is driven by width classes (phone <600, tablet <840, desktop).

---

## 1. Color

### 1.1 Raw palette (`src/qml/Logos/Theme/ColorPalette.qml`)

Consumers must NOT use these directly (README.md:260: "reference `Theme.palette.surfaceRaised`, not `Theme.colors.gray360`").

| Group | Token = hex (line) |
|---|---|
| Base | white `#FFFFFF` (10), whiteOpacity06 (11), whiteOpacity63 (12), black `#000000` (13), blackOpacity10 (14), blackOpacity50 (15) |
| Greys, light | gray50 `#FAFAFA` (18), gray100 `#EBEBEB` (19), gray200 `#D9D9D9` (20) |
| Greys, dark | gray300 `#434343` (21), gray320 `#343434` (22), gray330 `#333333` (23), gray340 `#2F2F2F` (24), gray350 `#515151` (25), gray355 `#595959` (26), gray360 `#232323` (27), gray370 `#1F1F1F` (28) |
| Greys, mid | gray390 `#A9A9A9` (29), gray400 `#A4A4A4` (30), gray500 `#969696` (31), gray550 `#808080` (32), gray600 `#717784` (33, bluish), gray700 `#5C5C5C` (34) |
| Greys, deep | gray800 `#2B303B` (35, bluish), gray850 `#262626` (36), gray875 `#1C1C1C` (37), gray925 `#141414` (38), gray900 `#171717` (39), gray950 `#0E121B` (40, blue-black), gray975 `#101214` (41) |
| Grey alphas | gray500@35% (42), gray550@7% (43), gray550@20% (44), gray550@30% (45) |
| **Orange (Primary/Accent)** | orange300 **`#ED7B58`** (48), orange300@40% (49), orange350 `#FF6F42` (50), orange400 `#FF8800` (51), orange450 `#FF4911` (52), orange400@30% (53), orange500 `#F55702` (54), orange600 `#F57A02` (55), orange700 `#BF5104` (56), orange800 `#8F3C03` (57) |
| Peach | peach100 `#FFD5C0` (60) |
| Red (error) | red400 `#FF736A` (63), red500 `#FB3748` (64), red500@40% (65), red600 `#F44336` (66), red700 `#DC2626` (67) |
| Yellow (warning) | yellow400 `#FEBC2E` (70), yellow400@40% (71), yellow500 `#FFA726` (72), yellow300 `#EEF083` (73) |
| Green (success) | green400 `#6CCC93` (76), green500 `#49F563` (77), green500@40% (78), green600 `#19C332` (79), green700 `#16A34A` (80), green800 `#15803D` (81) |
| Blue (info) | blue400 `#4A90E2` (84), blue500 `#3578C7` (85), blue600 `#2563EB` (86), blue700 `#1D4ED8` (87) |
| Cyan | cyan400 `#29B6F6` (90), cyan500 `#0284C7` (91) |

### 1.2 Semantic Dark theme (`src/qml/Logos/Theme/DarkTheme.qml`) — use as `Theme.palette.<name>`

**Backgrounds and surfaces** (lines 6–18). Elevation goes from near-black up to charcoal:

| Token | Hex | Use |
|---|---|---|
| `background` | `#171717` | the page. Paint it with `LogosSurface { slot: "background" }` |
| `backgroundSecondary` | `#262626` | secondary button fill, text-field fill, menu/dropdown popup, dialog, tooltip |
| `backgroundTertiary` | `#1C1C1C` | |
| `backgroundElevated` | `#0E121B` | text-field border (blue-black) |
| `backgroundMuted` | `#808080` @ 7% | secondary hover, disabled button fill |
| `backgroundBlack` | `#000000` | current-page number in paginator |
| `backgroundInset` | `#141414` | table header cells (@60%) |
| `backgroundButton` | `#2F2F2F` | combo box, icon button, table header strip, selected section row |
| `surface` | `#343434` | cards (`LogosFrame`), tiles, checkbox box, menu-item hover |
| `surfaceRaised` | `#232323` | stat cards, sections' card, shortcut chip |
| `surfaceInteractiveHover` | `#434343` | tile/stat-card hover |
| `surfaceRecessed` | `#1F1F1F` | segmented track, paginator cells, stat card on a card |
| `surfaceContrast` | `#595959` | current page cell |

Note the naming quirk: `surfaceRaised` (#232323) is DARKER than `surface` (#343434).

**Text** (lines 20–25): `text` `#FFFFFF`, `textSecondary` `#A4A4A4`, `textSubtle` `#A9A9A9`,
`textTertiary` `#969696` (placeholders, icons, inactive tabs), `textPlaceholder` `#717784`, `textMuted` `#5C5C5C` (disabled labels).

**Borders and hairlines** (lines 27–36):

| Token | Value | Use |
|---|---|---|
| `border` | `#434343` | default 1px outline (secondary button, combo, card, menu, checkbox) |
| `borderSecondary` | `#2B303B` | |
| `borderTertiary` | `#969696` | |
| `borderTertiaryMuted` | `#969696` @ 20% | table row grid lines |
| `borderSubtle` | `#333333` | list separators, page-bar divider, search bar border |
| `borderHairline` | `#808080` @ 20% | tab bar track |
| `borderGlyph` | `#969696` @ 35% | info "i" ring |
| `borderInteractive` | `#434343` | |
| `borderDark` | `#2F2F2F` | |
| `borderStrong` | `#515151` | icon-button ring, sheet handle |

**Brand accent / primary** (lines 38–42, 59, 62–66). The brand accent is **coral-orange `#ED7B58`** (orange300).
- `primary` `#ED7B58`, `primaryHover` `#F55702`, `primaryPressed` `#8F3C03`, `primarySoft` `#FFD5C0`, `primaryForeground` `#FFFFFF`, `primaryBorder` = primary @ 40%.
- `accentOrange` `#ED7B58`, `accentOrangeMid` `#FF6F42`, `accentOrangeDeep` `#FF4911`, `accentBurntOrange` `#BF5104`, `accentYellowSoft` `#EEF083`.
- `focus` = `#FF8800` (solid focus ring for checkbox/radio/switch/segmented), `overlayOrange` = `#FF8800` @ 30% (the hover/press/focus ring on buttons, combo, fields, icon buttons).
- Brand imagery agrees with this. The app-icon samples are orange→pink/magenta gradients (`storybook/pages/sample-app-icon.png`, `assets/logos-storybook.png`). The onboarding backdrop is warm glowing orange tents under a deep-blue night sky (`src/qml/Logos/Icons/icons/onboarding-tents.jpg`, `LogosIcons.onboardingBackdrop`).

**Status** (lines 44–61): `success` `#49F563` (hover `#6CCC93`, pressed `#19C332`, border @40%); `error` `#FB3748`
(hover `#FF736A`, pressed `#F44336`, border @40%); `warning` `#FEBC2E` (hover `#FFA726`, border @40%); `info` `#4A90E2`; `notification` `#FB3748`.

**State and overlays** (lines 68–78): `hover` `#5C5C5C` (list-row hover), `pressed` `#262626`, `disabled` `#969696`,
`glassOverlay` gray550@7%, `glassStrong` gray550@30%, `overlayDark` `#1C1C1C`@30%, `overlayLight` white@6%, `scrim` black@50%.

Contrast caveat: white on `#ED7B58` is about 2.8:1. The DS accepts it (the theme validator only fails below 2:1, `docs/themes.md:46-52`).
A reviewer should not ask apps to change the brand primary for this. They should avoid small or thin text on orange beyond the button label, and must not put `textMuted`/`textPlaceholder` on anything that has to be read.

### 1.3 Light theme?
- **No built-in light theme.** Only "Dark" is registered (`src/qml/Logos/Theme/Theme.qml:134-135`, themeInfo has only `dark`). If there is no ThemeRegistry, "only Dark exists" (Theme.qml:130).
- Installable `theme.json` files may declare `"mode": "light"`. A light theme must set **every** colour (`docs/themes.md:33`, enforced at `ThemeStore.cpp:1942-1949`). `Theme.isDark` reads the mode (Theme.qml:178).
- The README still mentions a "Light/Dark toggle" in the storybook (README.md:89, 173), but `storybook/main.qml:158-164` actually has a "Next theme" button that cycles installed themes. Design reviews should treat the dark palette as the only target. Any colour must come from `Theme.palette` so that installed themes work.

### 1.4 `theme.json` format (`docs/themes.md:1-66`)
```json
{ "formatVersion": 1, "id": "yourname.ocean", "name": "Ocean", "author": "yourname", "mode": "dark",
  "palette": { "background": "#0B1E2D", "text": "#E6F1FA", "primary": "#14786E" },
  "gradients": { … }, "components": { "button": { "radius": 999, "primary": { "background": "#6B4BFF" } } } }
```
- The file is data only and is parsed in C++ against a whitelist. Nothing in it is evaluated (themes.md:3-5). The 64 KiB limit is at :66.
- Palette keys are DarkTheme names, written `#RRGGBB` or `#RRGGBBAA` (alpha last) (:28). `primaryForeground` is auto black/white when unset (:36-39).
- Text legibility is enforced. Install fails if text/status colours are below 2:1 on any background or surface (:46-55). Component labels warn below 4.5:1 for text and 3:1 for icons/marks (:181-183).
- `spacing`, `radius` and `typography` keys are accepted but **not applied yet** (:44-45).
- Hosts only: `ThemeManager.select/install/remove/setDensity`. Apps can read the theme but never switch it (:548-551).

### 1.5 Gradients (`docs/themes.md:68-148`)
- There are only **two slots**: `background` (page, spans the whole window, continued by `LogosPageBar` and the `LogosSidePanel` panel) and `primary` (primary button fill, switch on, slider/progress fill) (:82-85).
- "Everything else stays flat: cards, fields, tabs, menus, a disabled control… a gradient on every surface makes them all look the same." (:87-90)
- Built-in themes have **no gradients** (:70-71).
- Draw with `LogosSurface { slot: "background"; color: Theme.palette.background }` (:130-135). Hover/press over a gradient uses `stateLayer`: label colour @8% on hover, black @20% on press (:144-146; `LogosButton.qml:122-129`).

---

## 2. Typography, spacing, radii, sizes, density

### 2.1 Typography (`src/qml/Logos/Theme/Typography.qml`)
- Family: **Public Sans** (bundled Regular/Medium/Bold TTFs, :9-22, `Theme.typography.publicSans`). Mono is the platform `"monospace"` and is used for hex IDs, addresses and code (:24-27).
- Weights: `weightRegular` 400, `weightMedium` 500, `weightBold` 700 (:30-32).
- Sizes (:36-44), desktop / phone-wide view:

| Token | Desktop | Phone | Intended use |
|---|---|---|---|
| `mainTitleText` | 256 | 96 | splash / marketing |
| `displayText` | 40 | 28 | welcome / hero line |
| `pageTitleText` | 36 | 28 | page headline |
| `titleText` | 30 | 24 | section / dialog title |
| `panelTitleText` | 24 | 20 | panel / table title (reference app section titles, bold) |
| `subtitleText` | 16 | 16 | page subtitle / lead body; sub-headings ("Recent activity", bold) |
| `primaryText` | 14 | 14 | default body (LogosText default), tabs, checkbox label, table cells |
| `secondaryText` | 12 | 12 | captions; **all control text**: button labels (Medium), field input, combo value, table header (Medium) |
| `badgeText` | 8 | 10 (touch) | tiny |

- `LogosText` = `Text` with PlainText, Public Sans 14 Regular, `Theme.palette.text` (`src/qml/Logos/Controls/LogosText.qml:4-9`).
- Group headings in the reference app are 12px Medium `textSecondary`, with 16 above and 8 below (`storybook/pages/reference/SettingsPage.qml:27-35`).
- Badges are 11px Medium, ALL CAPS, letter-spacing 0.22 (`ControlTokens.qml:168-172`, `LogosBadge.qml:58-61`).

### 2.2 Spacing and radii (`src/qml/Logos/Theme/Spacing.qml`)
- Spacing: `tiny` 4, `small` 8, `medium` 12, `large` 16, `xlarge` 20, `xxlarge` 40 (:5-10).
- Radii: `radiusTiny` 2, `radiusSmall` 4, `radiusMedium` 6, `radiusLarge` 8, `radiusXlarge` 16, `radiusPill` 999 (:13-18).
- Which radius goes where: button 16 (XL). Field, combo, menu, checkbox, card, tooltip 4. Tile 6. Stat card, search bar, paginator cells, table header and nav rows 8. Dialog 8, sheets 16. Icon button, segmented control, switch and progress bar are pills.
- Page side margin: `Theme.pageMargin(w)` gives 16 phone / 20 tablet / 40 desktop (`Theme.qml:59-62`).

### 2.3 Sizes (`src/qml/Logos/Theme/Sizes.qml`)
- Control heights: `controlXSmall` 24, `controlSmall` 32, `controlMedium` 36, `controlLarge` 40, `controlXLarge` 44 (:5-9).
- Icons: 12 / 16 / 20 (:12-14). Strokes: `borderWidth` 1, `focusWidth` 2 (:17-18). `touchTarget` 44 (:21).
- Per-control defaults (`ControlTokens.qml`): button 44 (compact 32), field 40, combo 32, search 54, icon button 40, tab 40, list item 36, list row 52/64, menu item 32, table row 64 / header 36, paginator 36, segmented 40.

### 2.4 Density and touch
- Densities are `compact` ×0.85, `comfortable` ×1 (desktop default) and `touch` ×1.2 (Android/iOS default) (`ControlTokens.qml:139-145`, `Theme.qml:31`). Only the host sets density.
- `Theme.touch` is true at touch density OR in a phone-wide view (`Theme.qml:37`). Every tappable part is then ≥44×44. Small visuals keep their size inside a transparent margin (README.md:225-230).
- Long-press opens tooltips under touch, so **never put information only in a tooltip** (README.md:230, `docs/responsive.md:44-48`).
- `Theme.hasKeyboard` follows the platform, not the width. Shortcut hints show only where it is true (`Theme.qml:44`, responsive.md:50-53).

---

## 3. Designed controls: exact visual spec

"Designed" (final Figma styling) per README.md:32: `LogosButton, LogosCheckbox, LogosComboBox, LogosIconButton, LogosPaginator, LogosSearchBar, LogosTabBar, LogosTabButton, LogosTable + LogosTableColumn, LogosText, LogosTextField`.
The storybook's "Controls" section (`storybook/main.qml:42-56`) also lists `LogosBadge, LogosIcon, LogosArtwork, LogosTile, LogosToolTip` as designed.
Everything else is a **placeholder**: tokens are right but the visuals are provisional (README.md:30, 34). That includes Dialog, Menu, ListRow, Switch, SegmentedControl, Notice, StatCard, and **all Layouts** (README.md:60).

All colours below are defaults. Themes may override them via `Theme.controls.<kind>` (`docs/themes.md:150-544`).

### 3.1 LogosButton (`src/qml/Logos/Controls/LogosButton.qml`, tokens `ControlTokens.qml:64-92`)
- API: `text`, `variant` (`LogosButton.Variant.Primary | .Secondary`, **default Secondary**, :70, :85), `compact`, `leadingIcon` / `trailingIcon` (IconSpec: source, size 20, color, brightness), `radius`, `clicked()`.
- Geometry: height ≥44 (compact ≥32), min width 100 (compact 72), padding X 16 / Y 12 (compact 12 / 8), icon 20, icon-label gap 8, **radius 16** (`radiusXlarge`), so a compact 32px button is a full pill (:136-145; ControlTokens :65-84).
- Label: Public Sans **12px Medium**, centred, elides "…" (:146-148, :184-193).

| State | Primary | Secondary (default) |
|---|---|---|
| Rest fill | `primary` `#ED7B58` | `backgroundSecondary` `#262626` |
| Rest border (1px) | same as fill | `border` `#434343` |
| Label / icon | `primaryForeground` `#FFFFFF` | `text` `#FFFFFF` |
| Hover or keyboard focus | fill `primaryHover` `#F55702`, ring `overlayOrange` (#FF8800 @30%) | fill `backgroundMuted` (grey @7%, slightly lighter), ring `overlayOrange` |
| Pressed (wins) | fill `primaryPressed` `#8F3C03`, orange ring | fill `background` `#171717` (sinks), orange ring |
| Disabled | fill `backgroundMuted`, border `#434343`, label `textMuted` `#5C5C5C` | same |

Logic is in :107-117 (fill) and :161-167 (border: active = `isActive` = enabled && (pressed||hovered||activeFocus), `LogosAbstractButton.qml:41-42`). Primary takes the theme's `primary` gradient when enabled (:154).
Behaviour: pointer cursor, Tab focus, and Space/Enter show pressed and click on release (`LogosAbstractButton.qml:74-117`). Accessible.name = text (:150).

**What the DS intends instead of "generic grey buttons":**
- Exactly one filled **coral Primary** per decision point: the main action, placed last/right ("Back on the left with the main button on the right", `LogosWizard.qml:1-3`). Primary is rightActions in forms/dialogs (`storybook/pages/reference/SendPage.qml:275-287`).
- Secondary is not a light-grey bevel box. It is a **near-black (#262626) rounded-16 shape with a 1px #434343 outline and white 12px Medium text** that sinks to the page colour on press. Its hover/focus feedback is a **translucent orange ring**, so even neutral buttons carry the brand accent when interacted with.
- Buttons size to their label (min 100). Use `compact` in dense chrome. Buttons can carry 20px icons (leading/trailing).
- Destructive confirmations use the dialog pattern: Cancel (secondary) left, verb (e.g. "Remove") right (`SettingsPage.qml:134-140`). There is no red button variant. Destructive *rows* use `LogosListRow.destructive` (error colour title/icon).

```qml
LogosButton { text: qsTr("Send"); variant: LogosButton.Variant.Primary; onClicked: confirm.open() }
LogosButton { text: qsTr("Refresh"); compact: true; leadingIcon.source: LogosIcons.refresh }
```

### 3.2 LogosComboBox (`LogosComboBox.qml`, tokens `ControlTokens.qml:161-175`, menu tokens :311-326)
Closed control (extends Qt `ComboBox`):
- Height 32 (touch ≥44), padding X 10, **radius 4**, 1px border (:143, :151-152, :191-203).
- Fill `backgroundButton` `#2F2F2F`. Pressed fill `pressed` `#262626`. Disabled fill `backgroundSecondary` `#262626` with border `borderSubtle` `#333333`.
- Border `border` `#434343`. **Keyboard focus border is `overlayOrange`** (#FF8800@30%) (:198-202). There is no separate hover fill; hover only changes the cursor to a pointer (:346-348).
- Value text 12px `text` white. Placeholder (`placeholderText`, shown when nothing is selected) is `textTertiary` `#969696`. Disabled text is `textMuted` (:148-162).
- Chevron: a 20px `arrow-right-s-line` icon rotated 90° to point down, tinted the text colour (:164-189).

Dropdown popup:
- Opens **2px below** the box (`popupGap`, :210). It is at least as wide as the box and widens to the widest entry, up to 3× the box and the window (:211-219, `maxPopupWidthFactor` :52). It is as tall as its rows, then scrolls with `LogosScrollBar` (:220-268).
- Popup surface: `backgroundSecondary` `#262626`, 1px `border` `#434343`, radius 4 (:271-275). Entries are 12px white text with 12px side padding (:118-120, :320-336). The highlighted entry gets fill `surface` `#343434` (:337-339). There is **no checkmark or accent on the current item**, and entries have no separators.
- **Phone-wide window:** the list becomes a **bottom sheet**: page dimmed by `scrim` (black@50%), full-width entries, 16px top corners, a 32×4 drag handle (`borderStrong`), a 44px touch strip, and it slides in over 200ms OutCubic / out over 150ms (:66-88, :205-317). Entries are ≥44px under touch (:326-329).

**What the DS intends instead of "grey-box dropdowns":** the box is a dark #2F2F2F field (one step lighter than a field's #262626) with a thin #434343 line and an orange focus ring. The list floats as a dark #262626 card with a hairline border, and highlights in charcoal. On a phone it is a proper sheet, never a native/OS dropdown or a light-grey list. Be honest in review, though: the designed spec IS a dark-grey box. It is restrained, and the accent only shows on focus.
To avoid a "generic" look, the DS steers away from dropdowns altogether where a better control exists:
- `LogosSegmentedControl` for 2–4 visible options (pill track `surfaceRecessed`, chosen pill `surface`, `ControlTokens.qml:450-467`; responsive.md:224-227).
- `LogosListRow` with `value` + chevron opening a list for settings (SettingsPage.qml; mobile-ready-ui SKILL.md:50).
- `LogosMenu` (button-anchored, `popupUnder(button)`, SKILL.md:77) for actions.
- A picker in place of the page title (`LogosPageBar.leading`).

```qml
LogosComboBox {
    Layout.fillWidth: true
    model: ["Mainnet", "Testnet"]
    placeholderText: qsTr("Choose a network")
    onActivated: index => backend.setNetwork(index)
}
```

### 3.3 LogosTextField (`LogosTextField.qml`, tokens `ControlTokens.qml:210-232`)
- Height 40 (touch ≥44), default width 200 (use `Layout.fillWidth`), padding X 12, radius 4 (:58-61, :71-86).
- Fill `backgroundSecondary` `#262626`. Border 1px `backgroundElevated` `#0E121B`, which is nearly invisible at rest: the field reads as a filled dark slab.
- Focus border `overlayOrange` (#FF8800@30%). **Invalid** (a validator is set, text is non-empty and the input is not acceptable) gives a border AND text in `error` `#FB3748` (:52-56, :79-85, :125).
- Text 12px Public Sans white. Placeholder 12px `textTertiary` `#969696` (:105-125).
- `suffix` (unit such as "TestToken") sits at the end in `textSecondary` and takes at most half the width (:41-42, :132-145). `readOnly`, `echoMode`, `validator` are supported.
- Variants: `LogosTextArea` (border `border`, focus `primary` solid), `LogosSpinBox` (−/+ buttons `surface`) (ControlTokens :221-231).
- Errors and help text go under the field via `LogosFormField.help` / `.error`, not in tooltips.

### 3.4 LogosSearchBar (`LogosSearchBar.qml`, tokens `ControlTokens.qml:418-444`)
- Default width 400, height **54** (touch ≥54), padding 8/8/8/10 "Match the figma spec" (:91-98). Radius 8.
- Fill `background` `#171717`, which is the same as the page, so it reads as an outlined well. Border 1px `borderSubtle` `#333333`. **Focus border is solid `primary` `#ED7B58`** (:105-116).
- Leading 20px magnifier and ✕ clear button (flat icon button, 20px with a 14px glyph) are tinted `textSecondary` `#A4A4A4`. Text white, placeholder `textTertiary`, default "Search..." (:118-176).
- Optional trailing **shortcut chip** (e.g. "Ctrl+K"): `surfaceRaised` `#232323`, radius 4, 1px `borderSubtle`, 12px Medium `textSecondary`, height 20. Shown only when `Theme.hasKeyboard` (:178-200). The shortcut itself is the consumer's own `Shortcut` (:44-59).
- `flat: true` draws no fill and no border (used as a whole bar on phone). `clearable` defaults to true. `submitted(text)` fires on Enter.
- Narrower than 200 (`search.minimumWidth`) it should fold to a 🔍 icon (`LogosSearchToggle`, page header/bar do it automatically).

### 3.5 LogosTabBar + LogosTabButton (`LogosTabBar.qml`, `LogosTabButton.qml`, tokens `ControlTokens.qml:515-534`)
- Tabs: height 40 (touch ≥44), padding X 8, icon 20, icon-label gap 6. Label **14px Medium** (`LogosTabButton.qml:26-41`).
- Inactive label/icon `textTertiary` `#969696`. **Active label/icon `primary` `#ED7B58`** (:17-18, :92, :100). There is no tab background or pill: tabs are text on the page.
- Selection is a **3px orange underline, rounded**, that slides under the current tab (200ms OutCubic) (`LogosTabBar.qml:52-53`, :347-372). It sits on a full-width 1px **track** in `borderHairline` (grey@20%) (:338-345).
- Keyboard focus on a non-current tab is a 2px `overlayOrange` underline, not a rectangle (`LogosTabButton.qml:46-59`).
- Overflow: tabs share the width equally and never cut a label. When crowded, the bar scrolls horizontally with ‹ › arrow icon buttons that fade from `edgeColor` (page background) (:20-29; responsive.md:213-217).
- Pair with `StackLayout { currentIndex: bar.currentIndex }` (:31-48).

### 3.6 LogosTable + LogosTableColumn (`LogosTable.qml`, tokens `ControlTokens.qml:536-554`)
- The table root is transparent. The **header is a rounded strip**: `backgroundButton` `#2F2F2F`, radius 8, height 36 (touch ≥44) (`LogosTable.qml:293-300`). Each header cell is overlaid with `backgroundInset` @60% (:316-319).
- Header text: 12px Medium `textSecondary` (:433-435). Sort affordance: stacked ▲▼ triangles 12×8, the active direction at full opacity and the other at 35% (:440-472). Sorting is consumer-driven (`sortRequested(role, order)`).
- Rows: **64px tall**, cells 14px `text`, padding 12. Rows are separated by 1px `borderTertiaryMuted` (grey@20%) lines (:542-556). There are no zebra stripes. Under touch only, a pressed row is `pressed` and a selected row is `primary` @18% (:491-494).
- Selection mode (`None/Single/Multi`) auto-prepends a checkbox column (40 wide, 44 touch). Multi gets select-all in the header.
- States: `loading`, `empty` + `emptyText` (centred, 14px `textSecondary`) (:683-686).
- Responsive: column `priority` (higher drops first) before horizontal scroll. `phoneCards` turns each row into a `LogosListRow` card on phone, with column `card: "badge" | "hidden"`. `rowMenu` (a LogosMenu) shows a visible ⋯ per row. `rowsOpen` shows ›. Nothing depends on hover or double-click (:22-49; responsive.md:200-209).

```qml
LogosTable {
    model: store.payments; phoneCards: true; rowsOpen: true
    rowMenu: LogosMenu { LogosMenuItem { text: qsTr("Open details"); onTriggered: open(table.menuRow) } }
    onRowClicked: (index, row) => { openRow = row; panel.panelOpen = true }
    columns: [
        LogosTableColumn { title: qsTr("To or from"); role: "counterparty"; minWidth: 120; fillWidth: true },
        LogosTableColumn { title: qsTr("Note"); role: "note"; minWidth: 140; priority: 1; card: "hidden" },
        LogosTableColumn { title: qsTr("Status"); role: "status"; minWidth: 110; priority: 2; card: "badge" }
    ]
}
```
(adapted from `storybook/pages/reference/ActivityPage.qml:102-130`)

### 3.7 LogosCheckbox (`LogosCheckbox.qml`, tokens `ControlTokens.qml:148-159`)
- Indicator 24px. The box inside is 20px (4px gap for the focus ring), radius 4, 1px border `border` `#434343` (:198-226).
- Unchecked fill `surface` `#343434`. **Checked fill `primary` `#ED7B58`** with a white rounded check stroke drawn on a Canvas (:223, :228-250).
- Focus is a **solid `focus` `#FF8800` 2px ring** with a gap. The comment explains that overlayOrange was invisible on primary (:206-216).
- Label 14px `text`, wraps. Disabled = whole control at 50% opacity and label `textMuted` (:191-193, :254-265). Spacing 8, padding 4. Touch floor 44.

### 3.8 LogosIconButton (`LogosIconButton.qml`, tokens `ControlTokens.qml:240-277`)
- **Circular pill**, 40px (touch: same visual inside a 44px hit area), icon 20 (:249-253, :267-301).
- Rest: fill `backgroundButton` `#2F2F2F`, 1px ring `borderStrong` `#515151`, icon tint `textTertiary` `#969696` ("matches the figma's #969696 chip spec", :217-218).
- Hover/focus: fill `backgroundMuted`, ring `overlayOrange`. Pressed: fill `background` `#171717`, ring `overlayOrange` (:270-278, :327-337).
- Disabled: fill `backgroundButton`, whole control at 40% opacity (:271-272, :305).
- `flat: true` is the ghost variant with no fill or ring, icon `textTertiary` (copy button / search ✕ / tab arrows). The info variant `LogosInfoButton` has a 16px ring `borderGlyph` that turns white on hover.
- **Has no `Accessible.name` by default.** The app must set one (e.g. `Accessible.name: qsTr("Delete")`) as SearchBar does for its ✕ (`LogosSearchBar.qml:171`).

### 3.9 LogosPaginator (`LogosPaginator.qml`, tokens `ControlTokens.qml:258-269`, :380-387)
- Cells and arrows are 36px (touch ≥44), gap 8 (:106-107).
- Page cells: radius 8, fill `surfaceRecessed` `#1F1F1F`, 1px `borderStrong` `#515151`, number 14px Medium `textMuted` `#5C5C5C`. **Current page**: fill `surfaceContrast` `#595959`, no border, number in **black** `#000000`. Pressed is `pressed` (:445-501).
- Focus is a 2px `overlayOrange` ring (:364, :482-486).
- « ‹ › » are flat icon buttons tinted `text` white (:396-436, :520-560). Ellipsis "…" cells are not clickable (:456-462).
- Info text ("Showing 1–20 of 340") is 12px `textMuted` on the left (:383-387). The page-size combo ("20 / page") is restyled as a paginator cell, 80–130px wide (:576-589).
- When narrow it drops the page-size selector, then the info text, then condenses to ‹ 4 / 10 › (:26-30; README.md:240).

### 3.10 Others worth knowing (designed or commonly used)
- **LogosBadge**: text/icon tinted `color` (default `accentOrange`), fill = colour @18%, 1px border in the colour, radius 4, 11px Medium CAPS (`LogosBadge.qml:13-17`, :58-62). Status badges map Confirmed→`success`, Failed→`error`, else `textSecondary` (`ActivityPage.qml:71-77`).
- **LogosMenu / LogosMenuItem** (placeholder): popup `backgroundSecondary` + `border`, radius 4. Items 32px, padding 12, 14px text. Hover `surface`. Focus 1px `overlayOrange` (`LogosMenuItem.qml:16-36`). On phone it is a bottom sheet.
- **LogosListRow** (placeholder): 52px (64 with subtitle), padding 16. Title `text`, subtitle/value/chevron `textSecondary`. Hairline `borderSubtle`. Hover `hover` `#5C5C5C`. Selected `primary`@18%. `destructive` gives `error` colour. `accessory: LogosSwitch` (`LogosListRow.qml:11-33`, `ControlTokens.qml:286-308`).
- **Cards**: `LogosFrame` (surface #343434, 1px border, radius 4, no shadow), `LogosStatCard` (surfaceRaised, radius 8, no border), `LogosTile` (surface, radius 6, borderSubtle → border on hover). Shadows are off in built-in themes (`ControlTokens.qml:100-146`).
- **LogosNotice** severities Info/Success/Warning/Error, coloured from the palette ("never hardcode a hex"). Inline errors are not dismissible. Standing notices are closable and never timed. Use `LogosToast` for transient messages (`LogosNotice.qml:9-50`).
- **LogosStateView** for loading/empty/error, e.g. title "Couldn't load packages", message "Check your connection and try again.", action "Try again" (`LogosStateView.qml:9-31`).
- **LogosToolTip**: `backgroundSecondary` bubble with a tail, text white@60%, 20px tall, radius 4.

---

## 4. Layouts (`Logos.Layouts`): which one when

All layouts are currently "not designed" placeholders, but they are the required page skeleton (README.md:42-60; responsive.md:71-86). Each layout measures **its own width**, not the window's.
Tokens are in `src/qml/Logos/Theme/LayoutTokens.qml`.

| Layout | Use when | Phone / tablet / desktop behaviour | Tokens |
|---|---|---|---|
| `LogosPageBar` (`Layouts/LogosPageBar.qml:1-30`) | First row of a page that goes deeper (detail views): title or picker (`leading`), ‹ `canGoBack`, search, icon-button `actions`, ⋯ `menu` | phone: 44px bar, search folds to 🔍 and takes the whole bar when open; wider: 56px, search field shown. Divider `borderSubtle`, which turns `primary` while searching | pageBar.height 56 / phone 44 (:38-40) |
| `LogosPageHeader` (`LogosPageHeader.qml:1-30`) | Head of a top-level page in a Basecamp tab: title + subtitle + search on the right | phone: search is a 🔍 at the end of the title line and opens across it; `shortTitle`, `subtitleOnPhone`; `canGoBack` adds ‹ | search width 400, min 200 |
| `LogosSections` (`LogosSections.qml:1-30`) | Multi-section apps (Settings, the reference Wallet): list of sections + current section in a card | tablet/desktop: list 168/200 beside a `surfaceRaised` radius-16 card; phone: list is the page, section opens under a "‹ Title" row. **No ☰ drawer.** One way back via `canGoBack/backTitle/backRequested` | sections.listWidth 200 / tablet 168 (:52-55) |
| `LogosListDetail` (`LogosListDetail.qml:1-30`) | The open item IS the point (inbox, settings page) | tablet: list 320 + detail; desktop list 360; phone: detail replaces list, ‹ back. `detailActions` are a top row, or a bottom thumb bar on phone. `divider` hairline | listDetail 320/360 (:33-36) |
| `LogosSidePanel` (`LogosSidePanel.qml:1-30`) | The page is a table/thread and the item detail is secondary | tablet+: 320 panel beside the content (table drops columns), ✕ closes; phone: panel is the page. `backInHost` inside Sections | sidePanel.width 320 (:43-45) |
| `LogosCardGrid` (`LogosCardGrid.qml:1-24`) | Dashboards (stat cards), catalogues (tiles) | equal columns at `minimumCellWidth` (stat 150; tiles 104/140/180), max 1200 wide, centred; `balanced`: never a lone card on the last row (4 → 4, 2×2, 1, never 3+1) | cardGrid (:10-16) |
| `LogosCardPair` | A main card + a side card (chart + latest blocks) | side by side 2:1 while main ≥400 and side ≥220, else stacked | cardPair (:18-21) |
| `LogosFormLayout` + `LogosFormField` (`LogosFormLayout.qml:1-26`, `LogosFormField.qml:1-24`) | Any form | desktop: labels beside (label column 200), max 720 wide, buttons together at the end, main last; tablet: labels above, `narrow` fields pair up; phone: one per row, buttons stacked full width, main last. Help/error text under the control | form.maximumWidth 720, labelWidth 200 (:23-26) |
| `LogosWizard` (`LogosWizard.qml:1-40`) | A task in steps (onboarding) | title, progress rail (4px bars, `primary` for done steps, `border` ahead), Back left / main button right that **names the outcome** ("Start node"), `nextHint` says why it is disabled; phone: only the current step is named and buttons stack. System progress afterwards goes in `LogosStageLane`, not wizard steps | wizard railHeight 4, nextMinWidth 160 (:64-68) |
| `LogosWelcome` (`LogosWelcome.qml:1-30`) | First screen of onboarding / wizard `welcome` | full-bleed backdrop under a scrim (default: orange tents photo), title, subtitle, `status` badge, primary ("Continue") + secondary ("Advanced"), four corner slots (brand, close, version, other); centred or left-aligned | welcome maxWidth 520, buttonWidth 320, buttonHeight 48, logo 48 (:57-62) |
| `LogosSidebarLayout` | Catalogue with filters | sidebar 200 while the content keeps 560, else the content alone and filters become pickers (`sideShown`) | (:47-50) |
| `LogosItemLayout` | A row/header/field+button that may wrap to two lines | leading / content / meta / trailing; meta moves under the content when the content would drop below 120 | itemLayout (:28-31) |
| `LogosOverflowRow` | Toolbar buttons | row while it fits, else ⋯ opening a `LogosMenu` with the same actions | |

Choice rules from `.claude/skills/mobile-ready-ui/SKILL.md:41-55`:
- several sections → `LogosSections` + `StackLayout`.
- dashboard → `LogosCardGrid` of `LogosStatCard`, plus `LogosCardPair`.
- table with secondary details → `LogosTable` (priority, phoneCards, rowMenu, rowsOpen) in a `LogosSidePanel`.
- inbox → `LogosListDetail`.
- form → `LogosFormLayout` in `LogosScrollView`.
- settings → one column of `LogosListRow`s ≤720 wide: chevron = goes somewhere, `value` = current setting, `accessory: LogosSwitch` = on/off, destructive group last.
- filters catalogue → `LogosSidebarLayout`.
- wrapping header/row → `LogosItemLayout` / `LogosOverflowRow`.
- loading/empty/error → `LogosStateView`.

The host frames the app, so apps must not build their own sidebar, rail or ☰ drawer (SKILL.md:28-39).

### Responsive rules (`docs/responsive.md`, `src/qml/Logos/Theme/Theme.qml:49-69`)
- Width classes: **phone < 600 ≤ tablet < 840 ≤ desktop** (Android window size classes), with margins 16 / 20 / 40.
- `Theme.windowClass(ownWidth)`: always pass the component's own width, never the window's or the screen's (responsive.md:30-36). `Theme.viewClass` is only for type size and touch.
- Test at **390, 700 (touch density) and 1280**. Done means no QML warnings, nothing past the sides, nothing tappable under 44, and the renders were looked at (SKILL.md:85-113).
- Responsive Don'ts (responsive.md:233-246):
  - fixed widths (`width: 560`, `Layout.preferredWidth: 800`). Use `Layout.fillWidth` or `Math.min(preferred, parent.width - 2*Theme.pageMargin(parent.width))`.
  - reading the window width.
  - `narrow ? a : b` branching in pages.
  - ☰ drawers.
  - hover-only UI or tooltip-only information.
  - numeric control sizes.
- Dialogs, menus and combos become bottom sheets on phone by themselves. Do not place them with fixed sizes (SKILL.md:82-83).

Canonical page skeleton (responsive.md:90-128):
```qml
LogosSurface {                       // not a Rectangle: lets a theme gradient show
    slot: "background"; color: Theme.palette.background
    ColumnLayout {
        anchors.fill: parent; spacing: 0
        LogosPageBar {
            Layout.fillWidth: true
            title: inbox.showingDetail ? current.subject : qsTr("Inbox")
            canGoBack: inbox.showingDetail
            onBackRequested: inbox.detailOpen = false
            menu: LogosMenu { LogosMenuItem { text: qsTr("Mark all read") } }
        }
        LogosListDetail {
            id: inbox
            Layout.fillWidth: true; Layout.fillHeight: true
            list: LogosListView { model: messages
                delegate: LogosListRow { width: ListView.view.width; title: sender; subtitle: subject
                                         onClicked: { open(index); inbox.detailOpen = true } } }
            detail: MessageView { message: current }
        }
    }
}
```

Form (from `storybook/pages/reference/SendPage.qml:263-319`):
```qml
LogosScrollView { id: scroll; anchors.fill: parent; contentWidth: availableWidth
    LogosFormLayout {
        width: Math.min(scroll.availableWidth, maximumWidth)
        leftActions:  [ LogosButton { text: qsTr("Clear") } ]
        rightActions: [ LogosButton { text: qsTr("Send"); variant: LogosButton.Variant.Primary } ]
        LogosFormField { label: qsTr("To"); help: qsTr("The address you are paying."); error: d.toError
                         LogosTextField { placeholderText: "0x…" } }
        LogosFormField { label: qsTr("Amount"); narrow: true; LogosTextField { placeholderText: "0.00" } }
    }
}
```

---

## 5. Rules and conventions (docs, skills, reference app)

### 5.1 Token discipline (`.claude/skills/add-control/SKILL.md`)
- "All defaults reference `Theme.*` tokens. Never hardcode a color, size, spacing value, font size, radius or border width." (SKILL.md:58)
- "Always reference `Theme.palette.*`, `Theme.spacing.*`, `Theme.typography.*`, `Theme.size.*`, `Theme.controls.*`". `tests/check-size-literals.sh` fails on size literals (SKILL.md:188; script lines 1-24).
- "Use `LogosText` for any text rendering" (SKILL.md:189).
- Figma values are canonical. If a value is missing, add a token rather than mapping to a "close enough" one (SKILL.md:60).
- Themable controls read colours from `Theme.controls.<kind>`, not raw palette (SKILL.md:59).
- Readers of sizes use `Theme.controls.*` / `Theme.size.*` so touch scaling works (responsive.md:55-56).
- Do not copy a DS control to dodge a size problem. Use its extension points (`cardDelegate`, `accessory`, `menu`, `body`) and report the gap (mobile-ready-ui SKILL.md:121-122).

### 5.2 Markup safety
- Text is **plain by default**: `LogosText`, every control that draws text with it, and `LogosToolTip` show markup literally. "Opt in with `textFormat: Text.StyledText` … where the text is your own; never for names, messages or anything else from outside the app." (README.md:38; `LogosText.qml:5`).
- "Text you didn't write (names, notes, errors from a backend) gets `textFormat: Text.PlainText`; long text elides or wraps. Never scroll a page sideways." (mobile-ready-ui SKILL.md:80-81).
- Theme files are data-only and whitelisted. Names may not contain `<>&`, control chars or invisible characters (themes.md:3-5, :26).
- Use `Text.ElideMiddle` for addresses and hashes (`LogosListRow.subtitleElide/valueElide`, responsive.md:230-231). `LogosAccountItem` cuts keys to both ends.

### 5.3 Accessibility and interaction
- Every tappable part is ≥44×44 under touch. For your own MouseArea, grow the hit area and keep the visual small (SKILL.md:72-74).
- Nothing needs hover or double-click. Row actions are a visible ⋯ (`LogosListRow.menu`, `LogosTable.rowMenu`). The touch path to a context menu is a long press (`LogosMenu.contextFor`). Menus open with `popupUnder(button)`, never at the cursor (SKILL.md:75-77).
- Never put information only in a tooltip. Use `LogosFormField.help` or a line in the card (SKILL.md:78-79; README.md:230).
- Every control is in the Tab chain. Space/Enter activate. Focus is always visible, even when a theme sets `borderWidth: 0` (themes.md:177-180).
- Buttons set `Accessible.name` from text. Icon-only buttons need an explicit `Accessible.name`. `LogosFormField` passes label/error as accessible name/description (`LogosFormField.qml:13-14`).
- Esc and the phone Back key do what ‹ does, and close search first (SKILL.md:64-65). There is one way back. Never a second back button (SKILL.md:119).
- Search never takes its own row on a phone (SKILL.md:66-67).
- Testability: give every tappable control an `objectName` and click by objectName, not visible text (SKILL.md:102-103).

### 5.4 Wording conventions (inferred from code and reference app; there is no explicit style guide)
- All user strings go through `qsTr()`.
- **Sentence case** everywhere: "Recent activity", "All activity", "Send again", "Open details", "Hide small payments", "No payments match".
- **Buttons are verbs that name the outcome**: "Send", "Remove", "Try again", "Start node". The wizard's main button "names what it does" and on the last step names the outcome (`LogosWizard.qml:3-4`, nextText doc). "Continue" is the default only for intermediate steps.
- **"…" (U+2026)** on menu items that open further UI ("Save As…", "Manage Repositories…", `LogosOverflowRowPage.qml:53-55`) and in placeholders ("Search activity…", "0x…").
- **Confirm dialogs**: the title is a question naming object and action ("Remove this wallet?", "Send %1 %2?"). The message states the consequence plainly ("Without your recovery phrase you can't get it back.", "A payment can't be taken back."). Cancel goes left, the verb right (`SettingsPage.qml:134-140`, `SendPage.qml:322-341`).
- **Validation errors** are short full sentences ending with a period that tell the user what to do: "Enter an amount.", "Enter an amount above 0.", "An address is 0x and 40 hex digits.", "That's more than your balance." (`SendPage.qml:250-258`). They appear only after the user has tried or typed something wrong (:247-248).
- **Empty/error states**: title + one helpful line ("No payments match" / "Try another name or note."; "Couldn't load packages" / "Check your connection and try again.").
- Help text is friendly and short ("Only you see it.", "The address you are paying.").
- Contractions are fine ("can't", "That's", "Couldn't").

### 5.5 Reference app (storybook "Reference app → Wallet", `storybook/pages/reference/`)
- `WalletApp.qml`: a `LogosSurface` root with slot "background", then `LogosSections` (Overview / Activity / Send / Settings) holding a `StackLayout`. Search is enabled only on Activity. A `LogosToast` shows success ("Payment sent").
- `OverviewPage.qml`: page title 24 Bold. A `LogosCardGrid` holds 4 `LogosStatCard`s, recessed with `surfaceRecessed` because they sit on the section card. "Recent activity" is 16 Bold. Below it, 3 `LogosListRow`s with chevrons, then a secondary "All activity" button.
- `ActivityPage.qml`: `LogosSidePanel` (`backInHost`) with a `LogosTable` (priority columns, phoneCards, rowMenu, status badges), a `LogosStateView` for no matches, and a Primary "Send again" panel action.
- `SendPage.qml`: `LogosFormLayout` with a confirmation `LogosDialog`.
- `SettingsPage.qml`: grouped `LogosListRow`s (12px Medium `textSecondary` group titles), switches as accessories, a network picker as a deeper level with value "In use", and a destructive "Remove wallet" last with a `LogosWarningDialog`.
- Tested at 390/700/1280 by `tests/tst_ReferenceApp.qml`.

---

## 6. Anti-patterns to flag in review

**Components**
1. Raw Qt controls instead of DS ones: `Button`, `ComboBox`, `TextField`, `CheckBox`, `TabBar`, `Switch`, `Slider`, `Menu`, `ToolTip`, `Dialog`, plain `ListView` rows → use `LogosButton`, `LogosComboBox`, `LogosTextField`, `LogosCheckbox`, `LogosTabBar`/`LogosTabButton`, `LogosSwitch`, `LogosSlider`, `LogosMenu`, `LogosToolTip`, `LogosDialog`, `LogosListRow`. A light-grey bevelled button or a white dropdown list is the telltale of Basic/Fusion style leaking through.
2. Hand-rolled `Rectangle` + `MouseArea` "buttons" or cards when `LogosButton` / `LogosIconButton` / `LogosTile` / `LogosFrame` / `LogosStatCard` exist. Copying and modifying a DS control instead of using its extension points.
3. Plain `Text` instead of `LogosText` (loses Public Sans, theme colour and the PlainText safety default).
4. A custom-built tab strip, pill or segmented toggle instead of `LogosTabBar` (orange text + sliding 3px underline) or `LogosSegmentedControl`.

**Colour and tokens**
5. Hardcoded hex colours (`"#333"`, `"white"`, `"orange"`), or `Theme.colors.grayXXX` / `Theme.palette.colors.*` instead of semantic `Theme.palette.*`. These break installed themes.
6. A second accent hue (blue/purple/teal brand buttons), or the accent used as decoration everywhere. The DS has one coral `primary`. Blue is only `info`. Status colours are only for status.
7. Several filled Primary buttons competing in one view, OR no Primary at all on a screen with a clear main action (everything a neutral grey button). Primary goes last/right. Expect one per action group.
8. Grey-on-grey low-contrast text: `textMuted` (#5C5C5C) or `textPlaceholder` used for content that has to be read. Primary text must be `text`; supporting text `textSecondary`/`textTertiary`.
9. Gradients on cards, fields, tabs or menus. Gradients belong only to the `background` and `primary` slots, via theme. Page painted with `Rectangle` instead of `LogosSurface { slot: "background" }`.
10. Drop shadows and elevation effects instead of 1px hairlines and surface steps (built-in themes have no shadows).
11. Light-theme-only assumptions (white panels, black text). The DS is dark-first.

**Sizing and layout**
12. Numeric sizes: font sizes not from `Theme.typography.*`, spacing not on the 4/8/12/16/20/40 scale, radii not from `Theme.spacing.radius*`, control heights as literals (they will not grow under touch).
13. Fixed widths (`width: 560`, `Layout.preferredWidth: 800`) and layout branching on window width, `Qt.platform.os` or screen size. Missing `Logos.Layouts` skeleton (no PageBar/PageHeader/Sections/ListDetail/SidePanel/FormLayout).
14. ☰ hamburger drawers, app-made sidebars or rails inside a Basecamp-hosted app, second back buttons, search taking its own row on phone.
15. Forms with no labels, or with labels as placeholders only. Errors in tooltips or popups instead of `LogosFormField.error` under the field. Errors shown before the user has acted. Primary not last.
16. Tables with zebra stripes, a heavy grid, or hover-only row actions. Missing `priority` / `phoneCards` / `rowMenu` for narrow widths.
17. Dashboards with 3+1 card rows (use `LogosCardGrid` balanced). Stat cards with fixed widths.

**Interaction, accessibility, copy**
18. Hover-only affordances, double-click-only actions, information only in tooltips, tap targets under 44 at phone width or touch density.
19. Icon-only buttons with no `Accessible.name`. Missing visible focus. Removing the orange focus ring.
20. `textFormat: Text.StyledText`/`RichText` on untrusted strings (names, notes, backend errors). Addresses and hashes end-elided instead of `Text.ElideMiddle`.
21. Copy: Title Case Everywhere, vague buttons ("OK", "Submit", "Yes") instead of outcome verbs, confirmation dialogs that do not state the consequence, missing "…" on items that open more UI, strings not wrapped in `qsTr()`.
22. Fixed-position dialogs/menus (`x/y/width` hardcoded), or custom dropdown popups. DS dialogs, menus and combos become bottom sheets on phone on their own.
