# 02 — Official Basecamp shell and apps: design language as shipped

> Snapshot as of 2026-12-17 (logos-design-system @ 2026-12-16). Paths are `<org>/<repo>/<path>:<line>` in the
> named GitHub repos; line numbers drift, so re-check before quoting one as current.

Scope: `logos-co/logos-basecamp` (shell), `logos-co/logos-package-manager-ui` (PMUI),
`logos-co/basecamp-installer-common`, `logos-co/logos-chat-ui`, and the forks
`xAlisher/logos-blockchain-ui`, `xAlisher/logos-execution-zone-wallet-ui` (LEZ wallet).
All paths below are relative to ``. Token hex values come from
`logos-co/logos-design-system/src/qml/Logos/Theme/{DarkTheme,ColorPalette,Spacing,Typography}.qml`
(the default dark theme). See the design-system research doc for the full token catalogue.

Screenshots viewed:
- `logos-co/logos-basecamp/docs/screenshots/optional-transitive-chat-checked.png` (full window: sidebar + Applications page + "Add Application" dialog)
- `logos-co/logos-basecamp/docs/screenshots/optional-transitive-package.png` (full window: Package Manager page + "Install Package?" dialog)
- `logos-co/logos-basecamp/docs/screenshots/optional-application-before.png`, `optional-package-before.png` (crops)
- `logos-co/logos-chat-ui/docs/images/exchange/01-alice-address.png`, `04-alice-replied.png` (Chat app, standalone 1024x768)
- App icons: `logos-co/logos-chat-ui/src/icons/messages-square.png`, `xAlisher/logos-blockchain-ui/src/icons/blockchain.png`, `xAlisher/logos-execution-zone-wallet-ui/src/icons/lez_wallet.png`

---

## 0. The look in one paragraph

Basecamp is a **dark, near-black, warm-neutral** desktop UI with a **single salmon/orange accent**
(`Theme.palette.primary` = `accentOrange` = `#ED7B58`). Everything is flat: no drop shadows on
pages, no gradients except the app icons and chat avatars. Structure comes from **tone steps**
(page `#171717` → panel/card `#262626`/`#232323` → control `#2F2F2F`/`#343434`) and from
**large radii** (16 px on panels and cards, 8 px on rows/buttons/pills, full pill on chips and
the composer). Type is **Public Sans**, white for primary text, greys `#A4A4A4`/`#969696` for
secondary/tertiary; big bold page titles (36 px) with a quiet grey subtitle under them.
The accent is used sparingly: primary button fill, selected tab underline, the 3 px
sidebar "active app" bar, the outlined `INSTALL` pill, checkbox fill, own chat bubbles,
hovered sidebar circle buttons. Status colours: success `#49F563` (vivid green), warning
`#FEBC2E`, error `#FB3748`, info `#4A90E2`.

---

## 1. Shell anatomy

### 1.1 Window

- Frameless window with self-drawn macOS-style traffic lights (`logos-co/logos-basecamp/app/window.cpp:200-206`,
  icons `app/icons/trafficlights/{close,maximize,minimise}.png`). The title bar is not a separate
  strip: the window background runs to the top edge, traffic lights float top-left (visible in both
  full-window screenshots).
- The whole window paints the theme background, gradient included, before any view draws
  (`src/MainContainer.cpp:209` `ThemeColours::paintBackground(this)`). Default dark theme: flat `#171717`.
- Main layout: `QHBoxLayout`, margins `8,8,4,8`, spacing 0 (`src/MainContainer.cpp:212-215`).
  Minimum window 360x480 (`src/MainContainer.cpp:362`).

```
┌───────────────────────────────────────────────────────────────────────────┐
│ ●●●                                                                       │
│ ┌──────┐  ┌─[tab: Welcome]─[tab: Chat ×]─[tab: Wallet ×]───────────────┐ │
│ │  λ   │  │                                                             │ │
│ │──────│  │   App area (a QQuickWidget per app, in a QDockWidget),      │ │
│ │ tent │  │   16 px rounded corners cut by the shell, 4 px gap under    │ │
│ │──────│  │   the tab strip. The app paints EVERYTHING inside.          │ │
│ │ app  │  │                                                             │ │
│ │ app  │  │                                                             │ │
│ │ ···  │  │                                                             │ │
│ │──────│  │                                                             │ │
│ │ (◎)  │  │   (System sections – Applications, Package Manager,         │ │
│ │ (◎)  │  │    Settings – replace the whole right side: no tab strip)   │ │
│ │ (◎)  │  │                                                             │ │
│ │Portab│  │                                                             │ │
│ └──────┘  └─────────────────────────────────────────────────────────────┘ │
└───────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Sidebar (`src/Basecamp/Sidebar/SidebarPanel.qml`)

- Fixed **80 px** wide QQuickWidget (`src/MainContainer.cpp:225-226`).
- It is a floating **card**: `background: Rectangle { radius: Theme.spacing.radiusXlarge /*16*/; color: Theme.palette.backgroundSecondary /*#262626*/ }`
  (`SidebarPanel.qml:68-71`) on top of a `LogosSurface { slot: "background" }` page (`:60-66`).
- Top to bottom (`SidebarPanel.qml:73-233`):
  1. Logos λ logo, 19x25, tinted with the text colour (`:76-84`).
  2. Hairline separator, `Theme.palette.borderTertiaryMuted` (= `#969696` at 20 %), 4 px side inset (`:237-243`).
  3. "Workspace" (tent icon) button (`:89-110`).
  4. Scrollable list of **app tiles** — loaded apps first, separator, then installed-but-not-loaded apps at 55 % opacity (`:137-186`; `SidebarAppDelegate.qml:83`).
  5. Bottom **circle buttons**: Applications, Package Manager, Settings (`:194-210`).
  6. Build footer text "Portable"/"Dev" at `Theme.typography.badgeText` (8 px), `textSecondary` (`:215-233`).
- App tile (`SidebarAppDelegate.qml`): row height 50, `LogosTile` 38x38 with the app's PNG icon
  (`:44-85`); active app = **3 px orange bar on the left edge** (`:62-69`):

```qml
background: Item {
    Rectangle { anchors.left: parent.left; width: 3; height: parent.height
                color: root.checked ? Theme.palette.accentOrange : "transparent" }
}
```

  Loading = an 8-dot rotating spinner in `textSecondary` (`:87-115`); a problem marker
  (`BrokenAppMarker`) sits top-right of the tile (`:117-132`). The app name is **only a tooltip**
  — icons are the only identity in the sidebar.
- Circle buttons (`SidebarCircleButton.qml:24-37`): 38x38, `radius: width/2`, fill `Theme.palette.surface`
  (`#343434`) idle, **orange fill + black glyph** on hover/checked. Same "orange chip,
  black glyph" treatment is reused on the Welcome page's action cards (`WelcomePage.qml:528-541`).

### 1.3 How an app is embedded

- Each `ui_qml` app gets its **own sandboxed `QQuickWidget` + QML engine**
  (`app/PluginLoader.cpp:649-662`), with context properties `logos` (the bridge) and `isActiveTab`
  (`:726-728`). Root item is sized to the view (`SizeRootObjectToView`).
- The widget is wrapped in a `DockCard` inside a `QDockWidget` tab (`src/WorkspaceArea.cpp:98-133, 459`):
  - **4 px gap** (`spacing.tiny`) between the tab strip and the app (`:114`);
  - **16 px antialiased rounded corners** painted over the app's corners in the window background
    colour (`CornerCutOverlay`, `:67-96`). The app therefore draws a full-bleed rectangle and gets
    rounded corners for free — **do not add your own outer radius/border/margin-to-window**.
- Tab strip (QSS, `src/WorkspaceArea.cpp:648-680`): tabs 20 px high, min 120 px wide, top radius 10,
  selected tab `backgroundSecondary` (`#262626`) with `textSecondary` label, unselected 60 % of that
  with `textTertiary`; a close "×" appears on hover on the left side (`:704-737`). Tab label = app
  `display_name`, icon = app icon. The first tab is the shell's Welcome page.
  Ctrl/Cmd+Shift+L toggles tabbed vs. side-by-side (`:303`), so **an app may be shown at half the
  window width** next to another app.
- The app view is told its width class (`Logos::ThemeManager::followViewWidth(root)`) and its
  position for background gradients (`ViewPlacement::follow`) (`src/WorkspaceArea.cpp:600-605`).
  `Theme.pageMargin(width)` / `Theme.windowClass` therefore work per-app.
- The shell does **not** set a clear colour on app views (only on its own views,
  `src/MainContainer.cpp:227, 250`): **the app root must paint its own background**.
- Sandbox: only `QtQuick*`, `QtQml`, `QtCore`, `Qt.labs.folderlistmodel`, `Qt.labs.qmlmodels`
  plus `Logos.Theme`, `Logos.Controls`, `Logos.Icons`, `Logos.Layouts` may be imported
  (`app/restricted/AllowedQtModules.h`, `app/restricted/SharedLogosModules.h:17-26`). No network,
  no files outside the install dir, no `Qt.openUrlExternally`, no WebEngine
  (`docs/spec.md:217-223`). `import Logos.X` is **always resolved from Basecamp's copy** of the
  design system — the app cannot ship its own Logos.* (this is how theming reaches apps).
- System sections (Applications = `app_manager_ui`, Package Manager = `package_manager_ui`,
  Settings) are pages in a `QStackedWidget`, not tabs: they take the whole right area, no tab strip
  (`src/MainContainer.cpp:236-258`; full-window screenshots).
- Crash state: the shell swaps the app for `AppStoppedPanel` — centred bold 16 px
  "%1 stopped unexpectedly" + `Close` (secondary) / `Reopen` (primary) (`src/Basecamp/Shell/AppStoppedPanel.qml:7-58`).

### 1.4 Shell's own pages (the reference look for apps)

- **Page background**: `LogosSurface { slot: "background"; color: Theme.palette.background }`, never a bare
  Rectangle, so gradient themes work (`CLAUDE.md` "Key Directories"; `WelcomePage.qml:103-108`,
  `SettingsView.qml:10,115`).
- **Page header** (Applications / Package Manager, screenshots): 36 px bold white title
  (`Theme.typography.pageTitleText`), 14–16 px grey subtitle directly under it, search bar
  top-right with a `⌘K` hint; content starts ~40 px below. Implemented by `LogosPageHeader`
  (PMUI) / `LogosSections` (Settings, `SettingsView.qml:118-123`).
- **Page margin**: `Theme.pageMargin(width)` = 16 / 20 / 40 px for phone / tablet / desktop
  (`Theme.qml:59-62`). Desktop pages therefore sit 40 px in.
- **Content panels**: large `surfaceRaised`/`backgroundSecondary` cards, radius 16, no border, no shadow.
- **Welcome page** (`Shell/WelcomePage.qml`): grey greeting "Welcome to Basecamp" + outlined orange
  `ALPHA` pill badge (`:149-180`), big `LogosSearchBar` (`:187-196`), two **ActionCards**
  ("Discover / Applications", "Manage / Packages") in a `LogosCardGrid` (`:220-243`): card radius 24,
  `backgroundSecondary`, 90 px circular icon chip, verb in `textTertiary` regular over noun in white
  bold, 20 px (`:495-567`).
- **Empty state** (`Common/EmptyView.qml:18-63`): centred column max 420 px wide: title 16 px medium
  white, subtitle 14 px `textSecondary` wrapped, optional `LogosButton` 8 px below.
- **Loading overlay** (`Common/LoadingOverlay.qml`): background at 65 % opacity + 36 px `LogosSpinner`, blocks input.
- **Status badge** (`Settings/ModuleStatusBadge.qml:11-21`): `LogosBadge` with colour by state —
  `info` main UI, `warning` missing deps, `success` loaded, `textTertiary` otherwise.
- **Dialogs**: `LogosDialog` / `LogosWarningDialog` (`Shell/IntentDialog.qml:16`,
  `Shell/ConfirmationDialog.qml:70`, `Shell/UninstallDialog.qml:12`). From screenshots: dialog surface
  `~#262626`, radius ~12–16, 1 px subtle border; title 30 px bold white with an optional red
  "!" circle icon for warnings; body 12–14 px grey; **buttons bottom-right**: secondary outlined pill
  ("Cancel": dark fill, light grey border) then **primary orange filled pill** ("Install") — both
  ~48 px tall, fully rounded. A close `×` in a small dark circle top-right on non-warning dialogs.
- **Shell rule**: hard-coded colours/sizes in `src/Basecamp` fail CI (`tests/theme-literals-check`,
  CLAUDE.md "Key Directories"). That is the bar apps are measured against.

---

## 2. Per-app analysis

### 2.1 Package Manager UI (`logos-co/logos-package-manager-ui`) — the most "canonical" app

Manifest `metadata.json`: `type: ui_qml`, `view: qml/PackageManager.qml`, `backend: module`,
`icon: src/icons/modules.png`. Hosted as a shell **section** (not a tab).

Screen structure (`src/qml/PackageManager.qml`):

```qml
Rectangle {                                   // :15
    color: Theme.palette.background           // :24  (#171717)
    ColumnLayout {
        anchors.margins: Theme.pageMargin(root.width)   // :42
        spacing: Theme.spacing.xlarge                   // 20
        LogosPageHeader { title: qsTr("Package Manager")
                          subtitle: qsTr("Manage your plugins and packages.")
                          searchPlaceholder: qsTr("Search packages…"); searchWidth: 605 }  // :46-69
        LogosNotice { … }  ×3                   // download / dev-build / error, :81-122
        LogosSidebarLayout {                    // :134
            side: CategorySidebar { … }         // "Categories" + "Types" nav lists
            LogosSidePanel {                    // :153  table ⇄ details
                panel: DetailsPanel { … }
                content: Rectangle { color: Theme.palette.surfaceRaised   // :181 (#232323)
                                     radius: Theme.spacing.radiusXlarge  // 16
                    TableHeader {…}  LogosStateView {…}  PackageList {…} } } } } }
```

- Ctrl+K opens search (`:71-76`), matching the shell's ⌘K hint.
- **Left nav** (`Panels/CategorySidebar.qml`): 200 px, section label 16 px regular white
  ("Categories", "Types"), items are `LogosItemDelegate` radius 8, selected = `backgroundButton`
  (`#2F2F2F`) fill + white text, idle = `textTertiary`, **no hover fill** (`:111-120`). A 1 px
  `borderSubtle` divider with 20 px margins between groups (`:72-79`).
- **Table header bar** (`Panels/TableHeader.qml`): `LogosItemLayout` with panel title "Packages"
  (24 px, screenshot), `LogosTabBar` with `LogosTabButton`s "All" (with icon) / "Installed" /
  "Not Installed" (`:81-94`) — selected tab = orange text + orange underline. Right side: filter
  `LogosIconButton`, then secondary `LogosButton`s "Install Local Package", "Reload", "Manage
  Repositories", collapsing into a `LogosOverflowRow` + `LogosMenu` when narrow (`:128-260`).
- **Table**: `LogosTable` + `LogosTableColumn` (`Panels/PackageList.qml:16-271`). Columns Package /
  Type / Installed / Source (GitHub glyph) / Available (`VersionPicker` = `LogosComboBox`, ~120 px,
  dark `#2F2F2F` fill, chevron) / Size / Released / Action / Description / trash. Header labels 12 px
  `textTertiary` with sort carets; rows ~80 px, separated by hairlines, no zebra; text 14 px white.
  Pagination (`LogosPaginator`: square page buttons, selected = lighter fill) + "20 / page" combo
  in the footer; empty footer hint "Select a package to view details." in `textMuted`.
- **Action pill** (`Controls/ActionPill.qml:111-191`): a `LogosBadge` with **outlined + 18 % tinted**
  fill, radius 8, height 22, ALL-CAPS label: Install = primary orange, Upgrade/Downgrade = info blue,
  Reinstall/installing = warning, Retry = error, Installed/no-op = grey on `backgroundButton`.
  While installing a 3 px `LogosProgressBar` runs inside the pill (`:193-208`).

```qml
color:           runnable ? d.baseColor(action, installing) : Theme.palette.textTertiary
backgroundColor: runnable ? Theme.colors.getColor(d.baseColor(...), 0.18) : Theme.palette.backgroundButton
borderColor:     runnable ? d.baseColor(...) : Theme.palette.backgroundButton
radius: Theme.spacing.radiusLarge;  implicitHeight: 22
```

- **States**: load error and unreachable repos use `LogosStateView` with a "Try again" button
  (`PackageManager.qml:227-241, 290-310`); "No repositories configured" is a hand-rolled copy of
  `EmptyView` (`:246-286`) — same typography, duplicated code. Notices are `LogosNotice` with
  `Info`/`Warning`/`Error` severity.
- **Details panel** (`Panels/DetailsPanel.qml`): `surfaceRaised`, radius 16 (`:30-32`); body is a
  **single `LogosSelectableText` block built from "Label: value\n" strings** (`:52-…, 186`) inside a
  raw `ScrollView` (`:177`). Functional but the least designed surface in the official apps — no
  key/value grid, no hierarchy.
- Words come from basecamp-installer-common's JS (`Installer/Stages.js`, `Availability.js`,
  `Downloads.js`): "Downloading…", "Queued", "Installing…", "Not available", "Can't upgrade"
  (`logos-co/basecamp-installer-common/qml/Installer/Stages.js:17-75`). Ellipsis is the real `…`.

### 2.2 basecamp-installer-common

No QML components at all: C++ model/rules + `.pragma library` JS for **words and tones only**
(README "What is in it"; `qml/Installer/*.js`). Design relevance: (a) status vocabulary is
shared and fixed — apps showing install/download state should reuse it; (b) `Trust.js`
`tone(verdict)` (`qml/Installer/Trust.js:67`) maps signing verdicts to check / warning / cross marks
in success / warning / error colours, shown by the shell as "Signed by Logos" lines
(`logos-co/logos-basecamp/src/Basecamp/Common/InstallTrustLine.qml`, `InstallTrustMark.qml`).
"Components and screens stay in each app."

### 2.3 Chat UI (`logos-co/logos-chat-ui`)

Manifest: `display_name: "Chat"`, `view: qml/ChatView.qml`, `backend: module`,
`icon: src/icons/messages-square.png` (256x256: concentric orange→yellow speech bubble on a dark
rounded square — the "flat orange glyph on charcoal" icon style).

Screen structure (`src/qml/ChatView.qml`):
- Root `Rectangle { color: Theme.palette.backgroundInset }` (`#141414`, darker than the shell
  page `#171717`) (`:20`); 12 px margins (`:130`), not `pageMargin`.
- `LogosListDetail` (`:143`), `listWidth: 320` (`:148`): left column = `ConversationsPane` +
  `AccountCard`; right = `LogosSidePanel` (`panelWidth: 280`, `:213`) containing
  `MessageThreadPane`, with a details/members side panel.
- Panels are **bordered cards**: `radius 16`, `backgroundTertiary` (`#1C1C1C`), 1 px
  `borderSubtle` (`ConversationsPane.qml:32-35`, `AccountCard.qml:66-69`). Screenshot confirms:
  three rounded outlined boxes on a near-black field.
- **Primary action** "New chat": full-width primary `LogosButton`, 40 px tall, radius 8, black
  plus icon + caret, opens a `LogosMenu` ("Direct message" / "Group") (`ConversationsPane.qml:~52-110`).
- **List row** (`ConversationDelegate.qml`): `LogosItemDelegate`, height 68, radius 6, selected =
  `surfaceRaised` + a 3 px orange left bar (screenshot), 40 px gradient avatar with 2-letter
  initials, name 14 px white, preview 12 px `textTertiary`, time 12 px **mono** right-aligned,
  unread count = orange pill with black text (`:60-170`).
- **Section header** (`PanelHeader.qml:25-60`): 12 px bold ALL-CAPS `textTertiary`, letter-spacing
  1.1, with a count pill (`backgroundMuted`, 1 px `borderSubtle`).
- **Thread**: header 40 px avatar + 16 px bold name + mono 12 px peer id, 1 px `borderSubtle`
  rule under it (`ThreadHeader.qml:65-141`). Bubbles: radius 16 with a 4 px "tail" corner; own =
  orange `primary` with black text, peer = `surfaceRecessed` + 1 px border (`MessageDelegate.qml:130-150`,
  `ChatUi/ChatTheme.qml:16-19`). Timestamps in mono 12 px. Day separator = small grey pill
  "Today" (`DayChip.qml`).
- **Composer** (`MessageComposer.qml:~33-37`): **full pill** (`radius: height/2`), `surfaceRecessed`,
  1 px `borderDark` → `borderStrong` on hover/focus, round orange send button on the right.
- **Identity / copy**: `AccountCard` shows avatar with a green online dot, short id in mono 16 px,
  "Online" in `success` 12 px, then the **full address in a field-like inset row**, middle-elided,
  mono 12 px, with a copy `LogosIconButton`; copying flashes "Copied to clipboard" in place of the
  value (`AccountCard.qml:366-416`).
- **Dialogs**: `LogosDialog` with `leftActions`/`rightActions`; "Cancel" + primary "Create", 36 px
  buttons; address entry is a mono `LogosTextArea` with placeholder "peer address (hex)..."
  (`NewConversationDialog.qml:13-70`).
- **Empty/loading**: plain centred 12 px `textTertiary` sentence ("No conversations yet. Use New chat
  to start one, or share your address so someone can reach you.") (`EmptyState.qml`,
  `ConversationsPane.qml:160`); message skeletons = `surfaceRecessed` rounded bars (`MessageSkeleton.qml:~35-45`);
  "Waiting for connection..." while offline.
- **App-local tokens**: `ChatTheme.qml` singleton layers bubble/avatar/selection roles **on top of**
  Theme tokens (never hex, except `avatarInk: Qt.rgba(0,0,0,0.74)`), with `TODO(upstream)` notes —
  a good model for apps that need roles the design system lacks.
- Icons: own monochrome 64 px PNGs (`src/qml/ChatUi/icons/*.png`, from `tools/icons/*.svg`) tinted
  via `LogosIcon`/`iconColor`.
- **Observed defect**: in both exchange screenshots the copy button, the thread-header details
  button and the send button render as **empty grey squares / an empty brown circle** — icon
  images failed to load in that build. Reviewers should flag "blank icon button" as a real risk
  when apps ship their own icon assets instead of `Logos.Icons`.

### 2.4 Blockchain UI (fork, `xAlisher/logos-blockchain-ui`)

Manifest: `display_name: "Blockchain"`, `view: qml/BlockchainView.qml`, **no `backend` key**
(the backend is reached via `logos.module("blockchain_ui")`), icon `src/icons/blockchain.png`
(white hexagonal "λ" mark on a red-orange radial gradient, full bleed).

- Root `Rectangle { color: Theme.palette.background }` (`BlockchainView.qml:489`).
- Not-ready state: centred 12 px `textSecondary` "Connecting to blockchain backend..." + `LogosSpinner`
  (`:491-502`).
- Page: 16 px margins (`spacing.large`, `:536`) — tighter than the shell's 40 px.
- **Header** hand-built: 30 px Logos glyph + "Blockchain Node" at **hard-coded `font.pixelSize: 28`**
  bold (`:620-633`), spacer, then secondary "Fund"/"Stop Mining" and **primary "Start Node"/"Stop
  Node"** at top-right (`:637-690`). → Primary page action lives in the header, right-aligned.
- Navigation: `LogosTabBar` with six `LogosTabButton`s (Node, Rewards, Explorer, Wallet, Mining,
  Settings) at 12 px (`:700-738`), a `StackLayout` below. A second-level vertical `SectionNav`
  (`controls/SectionNav.qml`, a `LogosListView` of `LogosItemDelegate`s, 160–200 px, selected =
  `surfaceRaised`, icon tinted `primary`) is used inside Wallet (`views/WalletView.qml:50`).
- **Dashboard** (`views/NodeDashboardView.qml`): `LogosNotice` "Back up your keys" (`:635-651`);
  a status `LogosFrame` (surfaceRaised, no border, radius 8) with the state word at **hard-coded
  32 px bold** in the state colour plus animated "..." dots (`:663-710`) and a `LogosStageLane`
  of `LogosStage`s Started → Online → Funded → Aged → Proposing → Earning (`:772-801`);
  then a responsive `GridLayout` of **`LogosStatCard`s** (up to 4 columns, 16 px gaps), each with a
  `LogosInfoButton` explaining the metric (`:808-930`). Missing values show "—".
- **Hash/address rows** (`controls/HashRow.qml`): label 110 px `textSecondary` 12 px, value mono
  12 px **middle-elided**, `LogosCopyButton` at the end. Used ~31 times — the fork's canonical
  "copyable id" pattern.
- Lists: blocks/claims are hand-rolled rows (`controls/BlockDelegate.qml`: hover
  `backgroundMuted`, hairline `borderTertiaryMuted`, `LogosBadge` radius 6) with a custom
  `TableHeaderCell` that uses **raw `Image`** for sort arrows (`controls/TableHeaderCell.qml:29-44`)
  instead of `LogosTable`.
- Dialogs: `LogosDialog` re-parented to `Overlay.overlay`, max 480 px, body 12 px `textSecondary`,
  Cancel in `leftActions`, primary in `rightActions` (`dialogs/ResetDatabaseDialog.qml:10-70`).
  The destructive "Delete and restart" is a **Primary (orange)** button — there is no destructive
  variant in `LogosButton` (`Variant { Primary, Secondary }`,
  `logos-co/logos-design-system/src/qml/Logos/Controls/LogosButton.qml:70`).
- Feedback: `LogosToast` bottom-centre, max 560 px (`BlockchainView.qml:96-114`).
- Onboarding: multi-step flow with `OnboardingChoiceCard` (`LogosFrame` surfaceRaised, 1 px `border`,
  radius 8, bold title + success `LogosBadge`) — **byte-identical** to the LEZ wallet's and modelled
  on the shell's `Shell/OnboardingChoiceCard.qml:7-60`.

### 2.5 LEZ Wallet (fork, `xAlisher/logos-execution-zone-wallet-ui`)

Manifest: `display_name: "LEZ Wallet"`, `view: qml/ExecutionZoneWalletView.qml`, icon
`src/icons/lez_wallet.png` (white ring + red wallet on orange radial gradient — same family as Blockchain).

- Root `Rectangle { color: Theme.palette.background }`, raw `StackView` switching
  Loading → Onboarding → Dashboard (`ExecutionZoneWalletView.qml:206`). Errors surface in a
  bottom `LogosToast` spanning the width, 8 s (`:183-196`); FFI error codes are mapped to human
  sentences (`:28-60`).
- Loading: centred `LogosSpinner` + 12 px `textSecondary` "Opening your wallet…" (`views/LoadingView.qml`).
- Dashboard (`views/DashboardView.qml:35-60`): 20 px margins, **two columns**: `AccountsPanel` at a
  fixed **40 % width** and `TransferPanel` filling the rest — no narrow-width fallback.
- `AccountsPanel`: card `backgroundSecondary`, radius 16 (`views/AccountsPanel.qml:47-48`); header
  "Accounts" at `titleText` (30 px) bold + compact "Refresh" button radius 8 (`:55-80`); sync status
  line "Up to date · block N"; group headers "Public Accounts"/"Private Accounts" on
  `backgroundTertiary` radius 4 strips with "+ Create" text buttons (`:222-310`) — **"+" typed as text**
  rather than an icon.
- Account row (`controls/AccountDelegate.qml`): raw `ItemDelegate` with hairline `border` divider,
  `LogosBadge` pill for the type with **hard-coded 9 px** label (`:76-80`), address as
  `LogosCopyableText` 14 px, balance in `primary` orange (`:97-111`).
- Transfer: `PillTabBar` — a custom segmented control (pill track `surfaceRecessed` + 1 px border,
  sliding `surface` pill, `radiusPill`, `controls/PillTabBar.qml:6-60`) for "Send" / "Bridge". This
  diverges from the underline `LogosTabBar` used by PMUI/Blockchain and duplicates
  `LogosSegmentedControl`.
- Forms: `LogosTextField` ×11, `LogosComboBox` account picker, `FilePathPicker`, progress text
  "Generating proof, please wait…".

---

## 3. Recurring patterns and inconsistencies

### 3.1 Patterns that define "Basecamp-looking"

| Pattern | Spec as shipped | Where |
|---|---|---|
| Page background | `Theme.palette.background` `#171717` (shell uses `LogosSurface{slot:"background"}`) | shell `WelcomePage.qml:103`, PMUI `:24`, Blockchain `:489`, LEZ |
| Page title | 36 px bold white + grey subtitle, search top-right with ⌘K | PMUI `LogosPageHeader`, shell Settings `LogosSections` |
| Page margin | `Theme.pageMargin(width)` (40 desktop) | PMUI `:42`, shell Welcome `:138` |
| Panel/card | radius **16**, `surfaceRaised` `#232323` / `backgroundSecondary` `#262626`, no shadow; border optional (Chat uses 1 px `borderSubtle`) | PMUI `:181`, LEZ `AccountsPanel:47`, Chat panes |
| Inner frame/tile | radius **8**, `surfaceRaised`, `LogosFrame` / `LogosStatCard` | Blockchain dashboard, onboarding cards |
| Left nav list | 160–200 px, `LogosItemDelegate` radius 8, selected = slightly lighter fill + white text, idle `textTertiary`/`textSecondary` | PMUI `CategorySidebar`, Blockchain `SectionNav`, shell Settings |
| Tabs | `LogosTabBar`/`LogosTabButton`: text tabs, active = orange text + orange underline | PMUI `TableHeader:81`, Blockchain `:700` |
| Selection marker | 3 px orange bar on the left of the selected row/tile | Sidebar `SidebarAppDelegate:62-69`, Chat conversation row |
| Primary action | one orange filled `LogosButton` (`Variant.Primary`), **top-right of header** or **bottom-right of dialog**; secondary actions are dark outlined buttons to its left | Blockchain header, all dialogs, Chat "New chat" (top of list, full width) |
| Status badge | `LogosBadge`, ALL-CAPS, coloured outline + ~18 % tint, radius 8 (or pill) | PMUI `ActionPill`, shell `ModuleStatusBadge`, Welcome `ALPHA` |
| Copyable id | mono 12 px, `ElideMiddle`, trailing `LogosCopyButton` / icon button, often on an inset field | Blockchain `HashRow`, Chat `AccountCard:366-416`, LEZ `LogosCopyableText` |
| Numbers/ids/times | `Theme.typography.mono` | Chat times & ids, Blockchain hashes |
| Info affordance | `LogosInfoButton` (ⓘ) beside a label opening an explanatory dialog | Blockchain stat cards (×31) |
| Empty state | centred, max ~420 px: 16 px medium title, 14 px `textSecondary` body, optional button | shell `EmptyView`, PMUI no-repos |
| Error state | `LogosStateView` (title + message + "Try again") or `LogosNotice` banner at top | PMUI |
| Transient feedback | `LogosToast`, bottom, ≤560 px | Blockchain, LEZ |
| Loading | `LogosSpinner` centred + one 12 px grey line ("Connecting…", "Opening your wallet…") ; skeleton bars in Chat | all |
| Dialog | `LogosDialog`, ≤480 px, title 24–30 px bold, body 12–14 px grey, Cancel left/secondary, confirm right/primary | all |
| Dropdown | `LogosComboBox`, dark `#2F2F2F` fill, chevron, radius ~6 | PMUI version picker |
| Missing value | em dash "—" | Blockchain, PMUI "Installed" column |
| Wording | sentence case labels, Title Case buttons ("Install Local Package"), real ellipsis "…" for in-progress, "Try again" | everywhere |

### 3.2 Inconsistencies / weak spots (good review fodder)

1. **Background tone differs per app**: Chat uses `backgroundInset` `#141414` with bordered
   `#1C1C1C` panels; PMUI/Blockchain/LEZ use `background` `#171717` with borderless `#232323/#262626`
   panels. Only the shell uses `LogosSurface{slot:"background"}`; every app uses a plain
   `Rectangle`, so **gradient themes stop at the app edge**.
2. **Margins differ**: shell/PMUI 40 px (`pageMargin`), LEZ 20, Blockchain 16, Chat 12.
3. **Headers differ**: PMUI uses `LogosPageHeader` (36 px); Blockchain hand-builds a 28 px header
   with a hard-coded size (`BlockchainView.qml:631`); LEZ has no page header, only a 30 px panel title;
   Chat has none.
4. **Hard-coded sizes** in the forks: `pixelSize: 28/32` (`BlockchainView.qml:631`,
   `NodeDashboardView.qml:685,704`), `pixelSize: 9` (`AccountDelegate.qml:80`), `radius: 2/3`.
   The shell forbids this in CI; apps don't enforce it.
5. **Tab styles diverge**: underline `LogosTabBar` (PMUI, Blockchain) vs. custom pill segmented
   `PillTabBar` (LEZ) vs. Qt tab strip (shell).
6. **Destructive actions are orange**: no danger variant, so "Delete and restart" looks like "Install".
7. **Raw Qt bits** remain: raw `Image` sort arrows (`TableHeaderCell.qml:29`), raw `ItemDelegate`
   rows, raw `ScrollView`/`StackView`, raw `Popup` (`PMUI Panels/RunActionsConfirm.qml:32`), and the
   shell's tab close button is Qt's `SP_TitleBarCloseButton` (`WorkspaceArea.cpp:713`). These are styled
   enough to pass, but they are where "default grey Qt" leaks (e.g. un-themed scrollbars, focus rings).
8. **PMUI details** is one big text block of "Label: value" lines (`DetailsPanel.qml:186`) — looks
   like a debug dump next to the polished table.
9. **Duplicated components**: `OnboardingChoiceCard` copied in shell, Blockchain, LEZ;
   empty-state column copy-pasted in PMUI instead of a shared control.
10. **Fixed-ratio layouts**: LEZ's 40 % accounts column and Blockchain's 6-tab bar do not adapt to
    side-by-side mode (half window) — the shell can show any app at ~half width.
11. **Blank icon buttons** in Chat screenshots (app-shipped PNG icons failed to load).
12. Text glyphs instead of icons ("+ Create", "+ Public account").

---

## 4. Third-party module structure (enough for design review)

`metadata.json` at the package root (examples: `logos-co/logos-chat-ui/metadata.json`,
`logos-co/logos-package-manager-ui/metadata.json`, `xAlisher/logos-execution-zone-wallet-ui/metadata.json`):

```json
{
  "name": "chat_ui",                 // module id; tab/tooltip fall back to it
  "display_name": "Chat",            // sidebar tooltip, tab title, catalogue name
  "version": "0.4.1",
  "type": "ui_qml",                  // QML app hosted in the shell
  "category": "chat",                // Applications/Package Manager category filter
  "description": "Chat App for Logos - Private messaging interface",  // shown in catalogue rows/dialogs
  "icon": "src/icons/messages-square.png",   // 256x256 PNG; sidebar tile + tab icon + catalogue
  "view": "qml/ChatView.qml",        // QML entry point (root item = the whole app area)
  "backend": "module",               // optional: C++ backend process (.rep codegen)
  "dependencies": [{ "name": "chat_module", "version": ">=0.4.0" }],
  "uses": [...], "provides": [...]   // optional app-to-app intents
}
```

- Entry QML: a single root item filling the tab (`SizeRootObjectToView`). Context properties:
  `logos` (bridge: `logos.module(name)`, `logos.model(name, "x")`, `logos.watch(promise, ok, err)`,
  `logos.isViewModuleReady(name)`, signal `viewModuleReadyChanged`, `logos.request(intent, …)`)
  and `isActiveTab` (`app/PluginLoader.cpp:726-727`; usage `BlockchainView.qml:16-40`).
  Apps should render a spinner/"Connecting…" until `viewModuleReadyChanged(name, true)`.
- Theme: apps simply `import Logos.Theme / Logos.Controls / Logos.Layouts / Logos.Icons`; the
  sandbox forces these to Basecamp's bundled design system (`SharedLogosModules.h`), so
  `Theme.palette.*` follows the user's theme/density choice live. Nothing is injected; an app
  that hard-codes hex will not follow theme changes.
- Icon: manifests at version ≥ 0.4 get `supportsFullBleedIcon` — the PNG fills the 38 px tile
  instead of being inset (`app/AppsModel.cpp:17-26`, `SidebarAppDelegate.qml:79`). Official icons are
  either full-bleed orange/red radial gradient with a white mark (Blockchain, LEZ, Storage) or an
  orange glyph on a charcoal rounded square (Chat). Avoid thin detail: it is shown at 38 px.
- Sandboxed imports: only QtQuick/QtQml/QtCore (+ two labs modules) and Logos.*. No WebEngine,
  no Qt5Compat effects, no network from QML.
- Width: the root gets `Theme.windowClass`/`pageMargin` per its own width
  (`followViewWidth`), so responsive layout is expected (see design-system `mobile-ready-ui` skill).

---

## 5. Checklist — to blend into Basecamp, an app must…

**Surface & frame**
- [ ] Paint a full-bleed root background with `Theme.palette.background` — preferably
      `LogosSurface { slot: "background"; color: Theme.palette.background }` so gradient themes
      continue across the window. No outer border, radius, shadow or window-edge margin of its own:
      the shell already rounds the corners at 16 px and adds the 4 px gap.
- [ ] Use `Theme.pageMargin(width)` for page padding (40 px desktop), not ad-hoc 12/16/20.
- [ ] Group content in flat panels: radius `radiusXlarge` (16) for panels, `radiusLarge` (8) for
      inner frames/rows/buttons; fills `surfaceRaised`/`backgroundSecondary`; no drop shadows,
      no extra gradients.

**Colour & type**
- [ ] Zero hex literals: every colour from `Theme.palette.*` (or an app-local token singleton built
      on Theme, like `ChatTheme.qml`). Every size from `Theme.typography.*` / `Theme.spacing.*`.
- [ ] One accent: orange `primary` only for the single primary action, selection markers, active tab,
      and key highlights. Status colours only for status (success/warning/error/info).
- [ ] Text hierarchy: white `text` for primary, `textSecondary` for body/labels, `textTertiary`
      for captions/column headers, `textMuted` for disabled. Public Sans via `LogosText`; mono
      (`Theme.typography.mono`) for addresses, hashes, ids, timestamps.

**Structure**
- [ ] Page header like the shell's: `LogosPageHeader` (36 px bold title, grey subtitle, optional
      search with Ctrl/⌘K). Primary page action top-right.
- [ ] Section navigation with `LogosTabBar` (underline tabs) or a left `LogosItemDelegate` list
      (≈200 px, radius 8, selected = lighter fill + white text). Don't invent a third tab style.
- [ ] Lists/tables: `LogosTable`/`LogosListView` + `LogosItemDelegate`; hairline separators, no zebra
      stripes, ~48–80 px rows, 12 px `textTertiary` headers; selected row = lighter fill and/or a 3 px
      orange left bar.
- [ ] Work at half window width (side-by-side mode) and narrower: no fixed-percentage two-column
      layouts without a stacked fallback (`LogosListDetail`, `LogosSidebarLayout`, `LogosSidePanel`).

**Controls**
- [ ] Only `Logos*` controls for anything visible: `LogosButton` (Primary orange pill vs Secondary
      dark outlined), `LogosTextField`, `LogosComboBox`, `LogosCheckbox`, `LogosSwitch`, `LogosMenu`,
      `LogosToolTip`, `LogosScrollBar`. No default-styled `QtQuick.Controls` (grey Fusion/Basic
      buttons, white text fields, native scrollbars).
- [ ] Icons from `Logos.Icons` (tinted via `LogosIcon`), not text glyphs ("+", "x") and not
      untinted PNGs; verify every icon actually renders (no blank grey squares).
- [ ] Badges as `LogosBadge`: ALL-CAPS, coloured outline + faint tint, semantic colour.
- [ ] Addresses/hashes: mono, `Text.ElideMiddle`, trailing `LogosCopyButton`, confirmation on copy.
- [ ] Explanations via `LogosInfoButton` / `LogosToolTip`, not long inline paragraphs.

**States & feedback**
- [ ] Not-ready/loading: centred `LogosSpinner` + one short `textSecondary` line ending in "…".
- [ ] Empty: centred title (16 px medium) + one-sentence hint + optional button (shell `EmptyView` shape).
- [ ] Errors: `LogosStateView` with "Try again" for blocking failures, `LogosNotice` banner for
      page-level warnings, `LogosToast` for transient results. Human sentences, never raw codes.
- [ ] Dialogs: `LogosDialog`/`LogosWarningDialog`, ≤480 px, Cancel (secondary) then confirm
      (primary) at bottom-right; destructive confirms worded explicitly ("Delete and restart").

**Identity**
- [ ] `display_name` short (one word if possible) — it is the tab title and tooltip.
- [ ] 256x256 PNG icon in the official family (orange/red radial gradient with white mark, or orange
      glyph on charcoal), readable at 38 px, manifest version ≥ 0.4 for full-bleed.
- [ ] Don't re-implement shell chrome inside the app (no own sidebar of apps, no own window title
      bar, no Logos λ logo header unless it is the app's identity).
