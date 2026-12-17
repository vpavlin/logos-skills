# 03 — Alisher's Basecamp apps: design patterns & taste

> Snapshot as of 2026-12-17 (logos-design-system @ 2026-12-16). Paths are `<org>/<repo>/<path>:<line>` in the
> named GitHub repos; line numbers drift, so re-check before quoting one as current.

Source: `xAlisher/*` (13 repos). All paths below are relative to
``. Screenshots were viewed directly; descriptions are of the real renders.

Two visual dialects show up across his work, and a reviewer should know both:

- **Dialect A, the "Logos design system" apps** (RLN, Booth, Receiver, Feedback, Docs, Address book,
  the ETH, BTC and Monero wallets, Keycard). They are built on `Logos.Controls` / `Logos.Theme`
  (`Theme.palette.*`, `Theme.spacing.*`, `Theme.typography.*`). Dark grey ground, Public Sans,
  outlined uppercase status badges, bordered cards, and orange (`primary` `#ED7B58`) kept for
  the one primary action and for links.
- **Dialect B, "Peers"** (peers-basecamp, and its precursor logos-chat-ui). It has a hardcoded
  brand skin: near-black `#0A0A0A` canvas, `#FF5000` orange accent, JetBrains Mono everywhere,
  flush 5×5 pixel identicons, hand-ported Lucide vector icons, and white-on-orange own bubbles.
  ADR 0005 says it outright: *"Peers parity beats the Logos design system in every conflict."*

Both dialects follow the same rules: colour only where it carries meaning, an honest state for
every condition, copy in plain sentences, and no control that does nothing.

---

## 0. Token reference (exact values)

### 0.1 Logos design system (vendored copy: `xAlisher/docs-logos/qml/Logos/Theme/DarkTheme.qml`, `ColorPalette.qml`)

| Token | Hex | Used by Alisher for |
|---|---|---|
| `Theme.palette.background` | `#171717` (gray900) | page ground |
| `backgroundSecondary` | `#262626` (gray850) | cards, panels, player bar, list container |
| `backgroundMuted` | gray550 @ 7% | WalletCard fill (Keycard) |
| `surface` | `#343434` | hover/selected rows, banners |
| `surfaceRaised` | `#232323` | Docs result cards, suggestion tiles |
| `surfaceRecessed` | `#1F1F1F` | Receiver station rows (inset look inside a panel) |
| `text` | `#FFFFFF` | primary text |
| `textSecondary` | `#A4A4A4` | descriptions, labels in DetailRows |
| `textTertiary` | `#969696` | timestamps, "Checked at…", step numbers, section headings |
| `textMuted` | `#5C5C5C` | empty-state text, idle pin icon |
| `textSubtle` | `#A9A9A9` | footnotes in dialogs |
| `border` | `#434343` | card borders |
| `borderHairline` | gray550 @ 20% | list containers, CmdBox, result cards |
| `borderSubtle` | `#333333` | separators between account rows |
| `primary` | `#ED7B58` (orange300) | primary button, links, now-playing line, active cog border |
| `success` | `#49F563` | ACTIVE / ANNOUNCE ONLINE / TOR READY badges, live dots, fingerprints |
| `warning` | `#FEBC2E` | IN PROGRESS, connecting, buffering, "replaces a pending tx" |
| `error` | `#FB3748` | NEEDS FUNDS / REFUSED badges, field errors, warn strips |
| `errorBorder` | (token) | the "both need funds" shared card border |
| `info` | `#4A90E2` | "on-demand" signer chip |
| `accentOrange` | `#ED7B58` | default `LogosBadge` colour, "blog" source badge |

Typography (`Typography.qml`): Public Sans; `panelTitleText 24` (page H1), `titleText 30` (dialog
title), `subtitleText 16` (card titles), `primaryText 14` (body), `secondaryText 12` (captions, all
supporting copy), and `Theme.typography.mono` = `"monospace"` for addresses, hex, CLI commands.
Weights: 400/500/700.

`LogosBadge` (`xAlisher/docs-logos/qml/Logos/Controls/LogosBadge.qml:8-65`) is an **outlined pill
tinted with its own colour**. The fill is `color @ 18%`, the border is `color`, the label is
`color`, 11px, medium, `letterSpacing 0.22`, `Font.AllUppercase`, and the radius is
`radiusSmall`. That is why every status in the screenshots reads as a small glowing outlined
capsule (green ACTIVE, amber IN PROGRESS, red NEEDS FUNDS, grey WAITING), never as a grey box.

### 0.2 Peers skin (`xAlisher/peers-basecamp/plugins/peers_ui/src/qml/Theme.js:27-79`, spec in `docs/DESIGN-SPEC.md`)

```
canvas #0A0A0A   pane #111111   panel #161616   border #2a2a2a (1px hairline, everywhere)
text #FAFAFA     textDim #6B7280   textFaint #4B5563 (placeholders, ALWAYS)
accent #FF5000   accentHover #FF7A33   accentPressed #CC4000   onAccent #FFFFFF ("never black")
bubblePeer #1F1F1F   unread/danger #EF4444   pulse #F59E0B   verified #1D9BF0
errorFill #5c1a1a   errorBorder #C62828   link #4EA3FF
JetBrains Mono: brand 16 Bold · title 16 Medium · body 14 · label 12 · caption 10 · code 13
space 4/8/12/16/24 · radius bubble 8, card 8, pill 999 · row 64 · header 56 · touch 44
avatar radius = 22% of side
```

Status colours in Peers: running = orange `#FF5000` (*"no green anywhere"*), starting = grey or
pulsing amber, error = red. Signature motion: an opacity pulse from 0.35 to 1.0, 550 ms per leg
(DESIGN-SPEC §3.6–3.7).

---

## 1. Per-app breakdown

### 1.1 RLN Membership (`xAlisher/rln-basecamp`), the cleanest example of Dialect A

**Purpose.** It answers one question: *"can this Basecamp send on Logos Messaging?"* The app is
read-only, and the README says so up front: it "sends nothing, signs nothing, moves no value, and
never starts the messaging node".

**What the screenshots show** (`docs/screens/01…09`):
- A single centred column with a form max-width on the dark `#171717` ground and wide side margins.
- **Header row.** H1 "RLN membership" (24px bold, white) with a small circled **(i)** right beside
  it. Under it sits a one-sentence grey description: "A membership lets this Basecamp send on Logos
  Messaging. The node gets one for each registry by itself." Top right is a compact pill
  **Refresh** button (rounded, dark fill, thin grey border, white label).
- A tertiary 12px line, "Checked at 10:54:58. Checks again every 10 seconds.", so the user always
  knows how fresh the data is.
- **Two stacked cards**, *Messaging* and *Mix*: `#262626` fill, 1px grey border, large radius,
  16px padding. Each has a bold 16px title on the left and an **outlined uppercase status badge**
  on the right (green `ACTIVE`, amber `IN PROGRESS`, red `NEEDS FUNDS`, grey `WAITING`). Below
  that comes a tertiary 12px "purpose" line ("To send through Mix, which hides who sent a
  message."), then a medium-weight state title ("Getting one automatically" / "Waits for
  Messaging" / "Active"), then a secondary detail sentence ("Leaf 41, up to 600 messages per epoch
  (10 min).").
- **Needs funds** (`04-needs-funds-cli.png`): one sentence explains *why* the free membership
  failed. Then come numbered steps "1 / 2 / 3", with the numbers bold in tertiary grey in their own
  narrow column. Step 1 shows the **full CLI command in monospace with a copy icon** ("nothing
  hidden behind an ellipsis"). Step 3 says what happens next ("Basecamp registers by itself once
  the funds arrive. Balance now: 0 TestToken."). Last is an orange underlined link, **"Details:
  account, cost, docs"**.
- **Details unfolded** (`04b`): a two-column grid with labels on the left (Needs to hold / Cost /
  Account / In hex / Initial key) and values on the right. Long IDs are middle-elided
  (`5YNjoF…5VniiL`), each with a copy icon. The allocator's raw answer follows in tertiary small
  text, then the docs URL as an orange link with a copy icon. The toggle now reads "Hide details".
- **(i) dialog** (`09-what-is-rln.png`): a modal on a dimmed page. Title "What is RLN?" Sections
  have small bold uppercase tertiary headings: **WHAT IS IT / WHY IT MATTERS / HOW YOU GET ONE /
  DOCS**. Each body is 2–3 sentences of 12px secondary text, line-height 1.3. The docs link is an
  orange underlined URL with a copy button and never opens a browser. A single pill **Close**
  button sits bottom right.

**QML highlights** (`src/qml/Main.qml`):
- Loading: `LogosStateView { kind: Loading; title: "Checking the messaging node…"; message: "This
  takes a few seconds." }` (47-54). Nothing renders until the first read is done ("U5: nothing is
  shown until the first read finished", line 30).
- Responsive header: a `GridLayout` with `columns: Theme.windowClass(root.width) === "phone" ? 1 : 2`
  (74-78). On a phone, Refresh drops under the heading so the heading and its (i) stay on one line.
- A **width-stable busy button**: two hidden copies measure "Refresh" and "Checking…", and the
  real button takes the max width so neighbouring text never re-wraps (110-134).
- Status → badge colour map (243-255), shown in §4.4.
- When both registries need funds from the same account, a single **shared card with
  `errorBorder`** states the total once (148-183), and each row then says "%1 TestToken of the
  total above is for this one." (278). He does not repeat information.
- Reusable inline `component`s: `StatusRow`, `RlnInfo`, `InfoSection`, `TopUpDetails`, `Step`,
  `DocsLink` (210-639).

### 1.2 Booth (`xAlisher/booth-basecamp`): broadcast a radio station

**Screens.** `demo-host-stream.png` is the early "Radio" app. Its header has the title "Radio",
the subtitle "Decentralized broadcast & discovery", and a **pill status chip** top right ("● Discovery
online", green dot plus text in a rounded dark pill). Below are a two-tab bar (Stream | Listen)
with an orange underline on the active tab, labelled fields (Station name, Visibility as orange
radio buttons, Description (optional)), and a compact **solid orange "Start" button**.
`booth1/booth2.png` (v0.2) show the header "Booth / Decentralized broadcast" with a green outlined
uppercase badge cluster on the right: `ANNOUNCE ONLINE` `SOURCE LIVE` `ONION READY`. The form uses
`LogosComboBox` dropdowns (Visibility, Privacy "Hide IP with Tor", Station identity "Derive from
Keycard"). **Every dropdown has a one-line hint under it** that explains the consequence (🧅
"Listeners reach you over Tor — your IP stays hidden and it works through NAT…"; 🔑 "A portable
key derived from your Keycard…"). There is a "✓ Keycard linked" state button with the 3-word
fingerprint `newborn vocalist uncut` in green beside it. Once live, a **"Stream credentials"** card
shows RTMP Server / Stream Key (masked, with Show / New / Copy) / Station fingerprint ("share so
listeners verify you") / Tor address ("stable · persists across restarts"). At the bottom is an
**Activity** log in monospace with timestamps, where success lines are green and neutral lines
grey, plus close and copy icons.

*Critical note for a reviewer:* in booth1/booth2 the Start/Stop/Copy/Show buttons are the DS
default **large grey rounded pills**. That is exactly the bland look the reviewer should flag.
The earlier Radio build (solid orange **Start**) and his later code both fix it: Receiver defines
its own filled `PrimaryBtn` because "design system ships only an outline LogosButton" (§4.1), the
current Booth source labels the main action **"Go live"** and writes it as *"the one primary
action, right after the last section; says why when it can't go"* (`radio_ui/qml/Main.qml:641-650`),
and RLN/Booth dialogs pass `variant: LogosButton.Variant.Primary` to the main action.

**QML** (`radio_ui/qml/Main.qml`):
- `Hint` component (288-292): 12px, `textMuted`, or `warning` amber when `warn: true`. Used under
  each dropdown (598-622), where the hint changes with the selection and turns amber for the
  riskier choice ("Local network only, and listeners can see your IP.").
- Option labels state the consequence, not the mechanism: `"Hide my IP (Tor)"` / `"Show my IP
  (local network only)"`, `"Public: listed for everyone"` / `"Private: only people you share it
  with"` (583, 600). The design doc `docs/design/station-identity-v2.md:59-62` records the rename
  from `Onion (Tor)` → **`Hide IP with Tor`**: *"say what it does to your IP"*.
- Advanced settings are folded behind a "▸ Advanced" disclosure (571-576).
- A disabled primary always has its reason under it: `Hint { visible: root.goLiveBlocker() !== "";
  text: root.goLiveBlocker() }` (648).
- `RlnMissingDialog.qml` (whole file, 96 lines): title "No messaging membership". The body says
  what is broken and what the impact is; a subtle line reassures ("Your stream keeps running; only
  finding it on other nodes waits for this."); another says where to get the fix. Buttons are
  **"Not now"** (secondary) and **"Open RLN Membership"** (Primary). They are right-aligned on
  desktop and stacked full-width on a phone with the main action last (69-94).

### 1.3 Receiver (`xAlisher/receiver-basecamp`): discover & listen to stations

**Screen** (`docs/screenshots/receiver1.png`): H1 "Receiver" with the subtitle "Discover & listen —
decentralized radio". Top right holds three green outlined badges (`DISCOVERING` `TOR READY`
`PLAYING`) and a small bordered square ⚙ cog. Below is "**Directory: Public** ✎". A large `#262626`
bordered panel holds **station rows**. Each row has a green 8px live dot, the station name (14px
white), an **orange "Playing now: Calibre — Live Set (PS06)"** line, and a grey identity line
"IP hidden by Tor · backfield aftermath frighten" (the PGP-word fingerprint). On the right are a
pin icon and a circular play/stop control: a green outlined circle with a filled ▶ when idle, a
white-outlined circle with ■ when playing. At the bottom is a **player bar** with an **orange 1px
border** while live, a ▶ glyph, the same three lines, an **animated 11-bar orange soundwave**, and
a round stop button. Under it is a monospace Activity log ("[17:11:41] ▶ playing …").

**QML** (`src/qml/Main.qml`):
- Palette aliases come only from semantic tokens: "no hardcoded hex (skill:
  logos-design-system-adoption)" (72-86).
- `PrimaryBtn` is a custom filled-orange CTA (340-365), quoted in §4.1.
- Header badges map live states to colours (412-449): `discovering`→success,
  `partial peers`/`connecting…`→warning, `disconnected`→error, `starting…`→textSecondary.
  Separate badges cover Tor (`tor ready/booting/failed`) and the player (`playing/buffering/connecting`).
- Station row (813-908): recessed fill `surfaceRecessed`, hover lifts to `background`, 8px dot,
  three text lines, a round 26px play control (outlined green, filled on row hover), and a pin
  that is muted grey until it turns orange when pinned or hovered. **Hover pre-warms the Tor
  circuit** (`onEntered: backend.prewarm(...)`, 890-892), so the app anticipates intent.
- The empty state never lies (910-922): "Looking for stations…" / "Starting discovery…" /
  "Disconnected — retrying…" / "Connecting to the network…". The comment reads *"don't claim
  'none announced' until the network is actually up"*.
- The loading block (925-958) shows "Connecting to station" with animated dots in a **fixed-width
  slot so the label doesn't shift**, plus rotating "patience lines" (130-162) in large white text:
  cypherpunk quotes and brand voice ("Slow radio is free radio.", "Can't be deplatformed if
  there's no platform."), drawn from a shuffle-bag so none repeats within a pass.
- Player bar (961-1062): the border is orange when live and amber while connecting. A breathing
  dot animates opacity 1→0.25 and scale 1→1.5 over 750 ms InOutSine. The decorative waveform
  (1028-1045) is a symmetric sine ripple from the centre bar.
- Phase is "DERIVED from the backend (never a timer)" (91-97): `idle/connecting/caching/playing`.

### 1.4 Peers (`xAlisher/peers-basecamp`): E2E messenger, Dialect B

**Screens** (`docs/screenshots/interop-desktop/*.png`). The layout has three panels:
- **Left nav rail** (~72px, `#111111`) with three Lucide line icons (chat, person, sliders). The
  active one is orange on a slightly lighter rounded square. At the bottom sit your own pixel
  identicon (orange/peach/black 5×5) and the short hex `c7a824c4` in a tiny grey caption.
- **Middle list** (~320px). The header has the wordmark **"peers"** in bold mono, a **28px rounded
  orange "+" button**, and an **8px orange node-status dot** (amber while starting). Conversation
  rows are 64px: a 40px identicon, the name in 16px medium, the preview in 12px grey, the time
  right-aligned. The selected row gets a **2px orange left edge** and a `#161616` fill.
- **Right pane**, near-black `#0A0A0A`. The chat header has a 32px identicon and the name. Own
  bubbles are **solid `#FF5000` with white text**; peer bubbles are `#1F1F1F`, with the sender's
  hex in a 10px caption above them and a 16px identicon beside them. Timestamps are 10px grey inside
  the bubble, bottom right. A quoted reply is an inset block inside the bubble with "You" in
  orange. Reactions are small round pills on the bubble edge. A **contact card in a bubble**
  (`27-alice-contact-card.png`) has a solid orange **Add** button and an orange-outlined **View**
  button.
- **Composer**: a full-width **pill** (`radius 999`, `#111111`, hairline border) with a
  placeholder "Message <name>", attach and location icons, and a 44px round button on the right
  that is a grey **mic** when empty and turns into an **orange send** once you type
  (`24-recording.png` shows red trash, a red dot, "0:01 · recording", and the orange send circle).
- **Context menu** (`23-bubble-action-menu.png`): a dark `#161616` card with a hairline border.
  The top row is quick reactions 👍❤️😂😮😢🙏 plus a "+", then a divider, then rows with a Lucide
  icon and label (Reply, Forward, Copy message, Pin), and the last row is **"Delete for me" in red
  with a red trash icon**. A 35% black scrim covers the background.
- **Settings** (`42-settings.png`): a "This device" card with the identicon and full address,
  **orange 12px section headings** (Notifications / Network / Security), and grouped cards of rows,
  each with a 16px label, a 10px grey sublabel, and a custom **orange pill switch** (white thumb)
  on the right. Inset hairline separators sit between rows. A read-only "Delivery preset
  logos.test" row comes with an explanation. "App lock (PIN)" is dimmed with a lock icon and a
  **"not available yet"** outlined pill.
- **Empty states** (`40-chats.png`, `41-contacts.png`): a centred 40px Lucide glyph in faint grey,
  a 14px dim title ("No conversations yet" / "No contacts yet"), and a 12px faint hint that tells
  you what to do ("Share your address so someone can reach you, or start one from Contacts.").
  The right pane says "Select a conversation" and shows **your address** so the empty screen is
  still useful.
- **Dialog** (`43-new-chat-dialog.png`): title "New conversation", a one-line explanation ("Paste
  the peer's address. They must be online at least once for their key package to be published."),
  an input with an **orange focus border**, and Cancel / Start buttons (Start stays dim until the
  input is valid).

**Spec/ADR**: `docs/DESIGN-SPEC.md` (776 lines), `docs/ICONS.md` (928 lines), `docs/HEXAVATAR.md`,
ADR 0005. See §3.

### 1.5 logos-chat-ui (`xAlisher/logos-chat-ui`): the precursor to Peers

`docs/screenshot.png` shows a terminal-flavoured two-panel chat: the title "`> λ chat`" in bold
mono, a solid **emerald `#10B981` "+ new"** button, conversation rows with a red round unread "1",
emerald own bubbles, dark `#1F1F1F` peer bubbles, everything in JetBrains Mono, a ">>" send
button, and a status bar ("New message from Peer" · "ID: LogosUser_857"). `ChatView.qml:13-24` holds
the palette, which is the Peers palette with an emerald accent. Peers later moved the accent to
orange, and DESIGN-SPEC loudly flags the old emerald doc as stale. The lesson: **commit to one
saturated brand accent and apply it consistently** (own bubble, CTA, active state).

### 1.6 Feedback (`xAlisher/feedback-bc`)

The H1 is "Feedback", the subtitle "Share your feedback with the Basecamp team", and a top-right
badge reads `Delivery connected` (success), `Delivery connecting…` (warning), or `Delivery
starting…` (`app-module/ui/Main.qml:165-175`). A **degraded banner** has a `surface` fill, an orange
border, and orange text: "⏳ N saved — will send when messaging is ready." (178-188). That is
honest queueing, not a failure. Below are `LogosTabBar` (Quick report | Questionnaire) and the form:
Title, Topic (`LogosComboBox`), Message (`LogosTextArea`) with a live "N / 2000" counter, Contact
(optional), the privacy line "Only the Logos team can read your response.", and a **full-width
Primary "Send"**. The 1–5 rating is a **row of five buttons where the chosen one becomes Primary**
(227-236), the same segmented pattern as FeeTierPicker. The confirmation reads "Thanks — your
feedback was sent." with a secondary "Send another". The icon (`feedback.png`) is a white
speech-bubble glyph on a flat `#F08060`-ish orange rounded square.

### 1.7 Docs (`xAlisher/docs-logos`): offline docs search

`qml/Main.qml`: the header has "Docs" (24 bold) on the left and, on the right, a tertiary meta line
("153 pages, last fetched: 08:20 07/08/26") followed by an **orange refresh icon plus "Fetch now"
text link**, which swaps to a spinner and "Fetching…" (244-284). Next is a `LogosSearchBar` with a
Lucide search icon, an inline clear ×, and a **Primary "Search"** button (287-317). The **empty
state is not blank** (323-367): the heading "Search the Basecamp and Logos docs and blog" sits over
**clickable suggestion tiles** (`surfaceRaised` with a hairline border; on hover the border turns
`primary` orange, with an orange search icon). No results reads: `No matches for "…". Try different
words.` (370-376). Result cards (379-436) have a title "Page › Heading", a source `LogosBadge`
(blog = orange, docs = green), a date, a snippet, and a link with a copy button. A whole-card tap
opens the detail view; code blocks are boxed monospace with copy buttons. README rule: links copy,
they never open a browser.

### 1.8 Address book (`xAlisher/basecamp-address-book`)

This is an intent-provider app. When another app asks, the header turns into the request: **"%1
wants a recipient"** / "%1 wants a LEZ account to bridge to", with the instruction "Pick a contact
to send their address back, or cancel." Row actions are **"Send this"** and **"Remove"**. Address
chips read `Blockchain 1a2b…` / `LEZ 9f…` (`src/qml/Main.qml:158-234`). The empty state explains
the value: "No contacts yet. Add a name with a Logos Blockchain address, a LEZ deposit code, or
both; apps that ask for a recipient or a LEZ account can then offer them." (248). Validation copy
is specific: "A Logos Blockchain address is 64 hex characters." / "That isn't a LEZ deposit code.
Copy it from the contact's LEZ wallet (Receive a deposit)." (294-296).

### 1.9 Ethereum wallet (`xAlisher/logos-eth-wallet-ui`)

There are five sections (Tokens, Send, Receive, Activity, Settings). The header always shows the
selected account and the portfolio scope. The UI is built from two shared kits, `kit/` (tx) and
`accountkit/` (accounts), which are copied verbatim across the wallets.
- **FeeTierPicker** (`src/qml/kit/FeeTierPicker.qml:8-31`): Low / Market / Fast as **three buttons,
  the selected one Primary, the others Secondary**. It is a segmented control, not a ComboBox.
- **TxReviewDialog** (`kit/TxReviewDialog.qml:11-159`) is the last screen before the signer. It
  lists DetailRows (label left in secondary 12px, value right-aligned, mono for addresses), then
  "Network fee" ("Pricing…" while busy, "—" when unknown), Nonce, a **warning-coloured** "replaces
  a pending transaction" line, the "Transactions to approve" numbered list ("1. Transfer ·
  0xab…cd · carries ether"), the note **"The signer asks once for all of them. Nothing is sent until
  it says yes."** (27), an error line, and **Back** (secondary, left) · spinner · **Confirm**
  (Primary, right).
- **TxAdvancedFields**: gas, fees and nonce sit behind an "Advanced" checkbox. Placeholders carry
  the suggested value ("Max fee (wei per gas, suggested 123)", "Nonce (next is 7)").
- The outcome dialog title is "Sent" / **"Not confirmed"** (for `stuck`, *"may be on chain, so never
  'Not sent'"*) / "Not sent" (`EthWalletView.qml:4083-4086`). A stuck nonce gets a warning line,
  a hint, and **"Resend with current fees"** (1625-1648).
- README verification copy: the header says **"Balances verified"**, never a generic "Verified".
  Unknown values render as an em-dash, never zero.

### 1.10 Bitcoin wallet (`xAlisher/logos-bitcoin-wallet-ui`) & Monero wallet (`xAlisher/logos-monero-wallet-ui`)

The READMEs (374 / 129 lines) are near-exhaustive copy specs. Every status sentence is written
out: "Synchronized · block N · from 8 Bitcoin peers", "Can't confirm the chain · no peer answered
· last block N, 2 hours old", "Reading the chain's headers… 84,000 of 157,000", "Checking block
filters… block 501,959 of 973,920 · 4%". The sync line **never says "Synchronized" unless a source
agrees**. Choices are **radio rows with a green "Recommended" badge and an (i) `ChoiceInfo`**
button that opens "What happens / Pros / Cons" (`BitcoinWalletView.qml:1843-1901`). The node sheet
is "one decision, read top to bottom… the radios are the state: there is no 'Use it' or 'Connect
to'". Monero shows secrets once and drops them; every password field sets `passwordMaskDelay = 0`
(`MoneroWalletView.qml:1147-1155`). "Show seed & keys" sits behind the password.

### 1.11 Keycard (`xAlisher/logos-keycard-ui`)

The wallet list is built from `WalletCard` (`src/qml/accountkit/WalletCard.qml`): `backgroundMuted`
fill, `border`, radius 6, a bold 16px title, a "Wallet ID `ab12cd34` master fingerprint" line (mono
value between two grey labels, 84-104), the wallet's own actions beside the title ("Add accounts",
"Rename…", "Verify wallet…", "Forget wallet…"), device strips (`backgroundSecondary`, radius 6,
**warn text in `error`**, with compact actions such as "Stop trusting", 138-180), a locked state
("Locked · its ID and accounts show once you unlock it in the Signer app." plus **Unlock**), and
account rows separated by `borderSubtle` hairlines. `PhraseGrid.qml:114-144` puts recovery words in
a **numbered 3-column grid of text fields** (2 columns under 380px). The number is drawn inside the
field in tertiary grey, paste spreads words across fields, space jumps to the next field, and the
fields are `ImhSensitiveData`. Destructive card operations require **typed confirmation**: `RESET`,
`ERASE`, `NO BACKUP`, `WRITE`, with the button disabled until the word matches and the hint "Type
RESET to confirm" (`CardAdministration.qml:47,60,169,187`). Ellipses mark actions that open a
further step ("Rename…", "Card administration…").

### 1.12 logos-basecamp-modules (`xAlisher/logos-basecamp-modules`)

This is the catalog/release infrastructure for `apps.alisher.xyz`, with no UI. Relevant to taste:
every app README opens with a signed-install banner ("✓ Signed by xAlisher") and a **one-line
changelog written as user-visible behaviour** ("v0.4.6: Refresh keeps one width while checking.").

---

## 2. Recurring patterns & principles

### 2.1 Visual
1. **The page skeleton**: an H1 (24 bold) plus a one-line `textSecondary` subtitle saying what the
   app is for, with a **status badge cluster** right-aligned on the same row, then content cards.
   Booth, Receiver, Feedback, RLN and Docs all use it.
2. **Colour is semantic, not decorative.** The ground is greys. Green means healthy/live, amber in
   progress, red needs action, orange is *the* action or *the* current thing (now-playing, links,
   active nav, selected row edge, own bubble). Grey text has 3–4 deliberate levels (text →
   secondary → tertiary → muted).
3. **Status is an outlined, tinted, uppercase badge**, never plain grey text. A live state gets a
   coloured dot; an in-flight state *breathes* (opacity/scale pulse) instead of spinning.
4. **Cards**: `backgroundSecondary` fill, 1px `border`/`borderHairline`, `radiusLarge`/`radiusMedium`,
   `spacing.large` padding. Rows inside panels are *recessed* (`surfaceRecessed`) and lift on
   hover.
5. **One filled primary per view**, the rest secondary/outline. Selection among N options is a
   **row of buttons where the selected one is Primary** (fee tier, 1–5 rating), or radios with a
   "Recommended" badge, rather than a grey dropdown.
6. **Machine text is monospace** (addresses, hex, CLI, logs, preset ids). Long values are
   **middle-elided** (`5YNjoF…5VniiL`) and always copyable, with a copy icon right beside them.
   Things copied are never truncated ("The whole command, as copied: nothing hidden behind an
   ellipsis").
7. **Identity is visual**: pixel identicons (Peers) and **3-word PGP fingerprints** (`newborn vocalist
   uncut`) shown in success-green as the human check.
8. **Icons are vector Lucide**, stroke-matched, tinted by state, and never emoji-as-icon (Peers
   ADR 0005). Emoji appear only as content or as a light inline cue in a hint (🧅, 🔑, ⏳).
9. **Motion is functional and small**: 120 ms colour/thumb transitions, 200 ms height easing,
   750 ms breathing, a decorative soundwave only while audio is actually out.
10. **Layout is stable**: fixed-width slots for animated dots, width-measured busy buttons,
    `elide` everywhere, `implicitHeight` sizing, and responsive column switches (`phone` → 1 column,
    labels above values under 400px, dialogs become stacked bottom sheets under 480px).

### 2.2 UX & copywriting
1. **Buttons are verbs naming the outcome**: "Go live", "Open RLN Membership", "Send this",
   "Resend with current fees", "Copy address", "Add accounts", "Stop trusting", "Not now". Busy
   labels use a gerund plus an ellipsis ("Checking…", "Resending…", "Fetching…", "Waiting for
   Keycard…"). A trailing "…" means another step follows ("Rename…", "Manage Tor…").
2. **Every description is one plain sentence about what it means for *you***: "To send through
   Mix, which hides who sent a message." / "Hide IP with Tor" instead of "Onion (Tor)" / "IP hidden
   by Tor" instead of "Anonymous" (the honest framing for a pseudonymous key).
3. **Explain why, then what to do, then what happens next**: RLN's needs-funds flow, the
   RlnMissingDialog, Bitcoin's sync line. Numbered steps when there is >1 action.
4. **Honest states**: never show zero for unknown (use "—"), never "Synchronized" without a
   source, never "none found" before the network is up, "Not confirmed" rather than "Not sent" when
   a tx may be on chain, and "not available yet" instead of a switch that does nothing ("a switch
   that flips and changes nothing is a lie about the product", `SettingsPanel.qml:220-221`).
5. **Freshness is visible**: "Checked at 10:54:58. Checks again every 10 seconds.", "153 pages,
   last fetched: …".
6. **Disabled things say why**: a `goLiveBlocker()` hint under the button, the new-chat "+" greyed
   until online ("a button that silently does nothing is worse than one that says it isn't ready",
   `PeersView.qml:293-296`), "Close this wallet to open another."
7. **Progressive disclosure**: (i) info dialogs with WHAT IS IT / WHY IT MATTERS / HOW…; "Details:
   account, cost, docs" folds raw values; "▸ Advanced" folds rare settings; the (i) behind radios
   gives Pros/Cons.
8. **Security-sensitive flows**: a review dialog *before* the signer, listing what leaves, to
   whom, on which network, max cost, nonce and each call. The reassurance copy: "Nothing is sent
   until it says yes." Typed confirmations (`RESET`, `ERASE`) for irreversible card ops. Secrets
   shown once, cleared on close, `passwordMaskDelay = 0`. "Only the Logos team can read your
   response." Read-only apps state that they are read-only. Never open a browser; links copy.
9. **Cross-app hand-offs by intent**, with honest fallback ("Not installed? Basecamp offers to
   install it from the apps catalog…").
10. **Personality where waiting is unavoidable**: Receiver's rotating cypherpunk patience lines.

---

## 3. How his specs/READMEs are written

He writes four kinds of documents, and a reviewer should emulate their shape:

1. **README = behaviour contract in prose** (RLN, ETH, BTC, Keycard). The structure:
   - an install banner (signed release + catalog) and a dated one-line changelog of *user-visible* changes;
   - a **one-sentence purpose** ("A very simple Basecamp app that answers one question: …");
   - a **state table**: `| Badge | Means |` (RLN), then a Mermaid flowchart of states, then
     `| State | What the person sees | What to do |`;
   - a **screens grid**: a 2-column markdown table of real screenshots, each captioned
     "**State**: one-line meaning";
   - "Where the numbers come from" (the exact backend calls and that nothing is hardcoded), "How
     it's built", "Build and test";
   - **every user-facing string is quoted verbatim** in the README, with the edge cases ("It never
     says 'Synchronized' when…").
2. **DESIGN-SPEC = token-level ground truth** (Peers, 776 lines). Every value is literal hex/px and
   cited `file:line`. Sections run colours → non-token literals → typography scale (with
   off-scale exceptions) → spacing/radii/borders/elevation/opacity/motion → dark/light → **per-component
   specs** (bubble, row, composer, header, empty, loading, buttons, inputs, badges, cards, menus,
   toast, avatar, brand) → **"Things you will look for and NOT find"**. Stale sources are called out
   in a bold CRITICAL box ("docs/theme.md IS STALE… the code wins").
3. **ADR / design contract** (`docs/adr/0005-…`, `docs/design/station-identity-v2.md`): Context →
   Decision (numbered rules) → Consequences. They include exact **copy changes** with rationale
   ("say what it does to your IP") and security notes.
4. **BRIEF / DESIGN / FURPS** (Booth, Receiver): binding "Feasibility insights" with ❌/✅
   corrections, an architecture ASCII diagram, risk → mitigation tables, a milestone table with
   "Proves" column, FURPS+ numbered requirements (F1.1, U2…), and explicit **Non-goals**.

Code comments carry the design reasoning inline (*why* a choice, with an issue number such as
`#34`, `#96`). A reviewer should expect a spec to answer: what does the person see in each state,
what exact words, what colour token, what happens next, and what is deliberately absent.

---

## 4. Exemplary QML snippets

### 4.1 Filled primary CTA (instead of the default grey pill), `xAlisher/receiver-basecamp/src/qml/Main.qml:340-365`
```qml
// #65 primary CTA — filled orange button (design system ships only an outline LogosButton)
component PrimaryBtn: Rectangle {
    property alias text: pbLabel.text
    property bool filled: true          // false = outline (secondary)
    signal clicked()
    implicitHeight: 40
    implicitWidth: pbLabel.implicitWidth + Theme.spacing.large * 2
    radius: Theme.spacing.radiusLarge
    color: !pbRoot.filled ? "transparent"
         : (pbArea.pressed ? Qt.darker(root.accent, 1.35)
         : (pbArea.containsMouse ? Qt.darker(root.accent, 1.15) : root.accent))
    border.width: pbRoot.filled ? 0 : 1
    border.color: root.accent
    Behavior on color { ColorAnimation { duration: 120 } }
    LogosText { id: pbLabel; anchors.centerIn: parent
        color: pbRoot.filled ? "#FFFFFF" : root.accent
        font.pixelSize: Theme.typography.secondaryText; font.weight: Theme.typography.weightBold }
    MouseArea { id: pbArea; anchors.fill: parent; hoverEnabled: true
        cursorShape: Qt.PointingHandCursor; onClicked: pbRoot.clicked() }
}
```
With the DS button, the equivalent is `LogosButton { variant: LogosButton.Variant.Primary }` for
the one main action (`xAlisher/booth-basecamp/radio_ui/qml/RlnMissingDialog.qml:84-93`,
`xAlisher/logos-eth-wallet-ui/src/qml/kit/TxReviewDialog.qml:150-156`).

### 4.2 Segmented picker instead of a grey ComboBox, `xAlisher/logos-eth-wallet-ui/src/qml/kit/FeeTierPicker.qml:8-31`
```qml
// Low / Market / Fast. The values are fee_module's own: slow, normal, fast.
RowLayout {
    id: picker
    property string tier: "normal"
    spacing: Theme.spacing.tiny
    Repeater {
        model: [["slow", "tierSlow"], ["normal", "tierNormal"], ["fast", "tierFast"]]
        LogosButton {
            objectName: modelData[1]
            text: Fees.tierName(modelData[0])
            variant: picker.tier === modelData[0] ? LogosButton.Variant.Primary
                                                  : LogosButton.Variant.Secondary
            onClicked: picker.tier = modelData[0]
        }
    }
}
```
The same pattern is used for the 1–5 rating in `xAlisher/feedback-bc/app-module/ui/Main.qml:227-236`.

### 4.3 A rich custom dropdown (when a ComboBox *is* right), `xAlisher/logos-eth-wallet-ui/src/qml/accountkit/AccountPicker.qml:36-79`
The closed control and every row render a **3-line identity** (name + mono short address + copy;
wallet + fingerprint; signer chips), not a single grey label:
```qml
LogosComboBox {
    implicitHeight: selectedLines >= 3 ? 96 : selectedLines === 2 ? 64 : 44
    leftPadding: 12; rightPadding: 36; topPadding: 6; bottomPadding: 6
    displayText: currentEntry ? Roster.summary(currentEntry) : placeholder
    ToolTip.visible: hovered && currentEntry !== null
    contentItem: AccountIdentity { entry: picker.currentEntry; lines: picker.selectedLines }
    delegate: ItemDelegate {
        height: 96; leftPadding: 12; rightPadding: 12
        enabled: picker.canPick(modelData); opacity: enabled ? 1 : 0.5
        background: Rectangle {
            color: row.highlighted || row.hovered ? Theme.palette.surface : "transparent" }
        HoverHandler { cursorShape: row.enabled ? Qt.PointingHandCursor : Qt.ArrowCursor }
        contentItem: AccountIdentity { entry: row.modelData }
    }
}
```
Signer chips are coloured by presence: `success` connected, `info` on-demand, `textSecondary`
absent (`accountkit/SignerChips.qml:14-24`).

A plain `LogosComboBox` is acceptable for him **only when its options are self-explaining
sentences and a consequence hint sits under it** (`xAlisher/booth-basecamp/radio_ui/qml/Main.qml:599-604`):
```qml
LogosComboBox { id: privacyBox; model: ["Hide my IP (Tor)", "Show my IP (local network only)"]
                Layout.fillWidth: true }
Hint { warn: privacyBox.currentIndex === 1
       text: privacyBox.currentIndex === 0
             ? "Your IP stays hidden and it works behind NAT. Listeners take a little longer to connect."
             : "Local network only, and listeners can see your IP." }
```

### 4.4 Status pill/badge mapping, `xAlisher/rln-basecamp/src/qml/Main.qml:236-255`
```qml
RowLayout {
    LogosText { Layout.fillWidth: true; text: statusRow.name
        font.pixelSize: Theme.typography.subtitleText; font.weight: Theme.typography.weightBold
        elide: Text.ElideRight }
    LogosBadge {
        text: ({ active: qsTr("Active"), automatic: qsTr("In progress"), topup: qsTr("Needs funds"),
                 refused: qsTr("Refused"), notStarted: qsTr("Not started"),
                 checking: qsTr("Checking"), waiting: qsTr("Waiting") })[statusRow.kind] ?? qsTr("Unknown")
        color: statusRow.kind === "active" ? Theme.palette.success
             : statusRow.kind === "automatic" ? Theme.palette.warning
             : (statusRow.kind === "topup" || statusRow.kind === "refused") ? Theme.palette.error
             : Theme.palette.textSecondary
    }
}
```
The Peers-dialect status dot with an onboarding pulse is `xAlisher/peers-basecamp/plugins/peers_ui/src/qml/PeersView.qml:315-318`:
`Rectangle { width: 8; height: 8; radius: 4; color: root.online ? Theme.accent : Theme.pulse }`.

### 4.5 Status card with purpose line, `xAlisher/rln-basecamp/src/qml/Main.qml:210-263`
```qml
component StatusRow: Rectangle {
    color: Theme.palette.backgroundSecondary
    border.color: Theme.palette.border; border.width: Theme.size.borderWidth
    radius: Theme.spacing.radiusLarge
    implicitHeight: rowCol.implicitHeight + 2 * Theme.spacing.large
    ColumnLayout { id: rowCol; anchors.fill: parent; anchors.margins: Theme.spacing.large
        spacing: Theme.spacing.small
        /* title + badge row (4.4) */
        LogosText { text: statusRow.purpose; color: Theme.palette.textTertiary
                    font.pixelSize: Theme.typography.secondaryText; wrapMode: Text.WordWrap }
        LogosText { text: statusRow.row.title; font.weight: Theme.typography.weightMedium }
        LogosText { text: statusRow.row.detail; color: Theme.palette.textSecondary }
    }
}
```

### 4.6 List row (Peers), `xAlisher/peers-basecamp/plugins/peers_ui/src/qml/ConversationRow.qml:7-85`
```qml
Rectangle {
    implicitHeight: Theme.conversationRowHeight            // 64
    color: selected ? Theme.panel : (hover.hovered ? Qt.lighter(Theme.pane, 1.25) : "transparent")
    Rectangle { visible: root.selected; width: 2; height: parent.height; color: Theme.accent } // accent edge
    HoverHandler { id: hover }  TapHandler { onTapped: root.clicked() }
    RowLayout { anchors.fill: parent; anchors.leftMargin: Theme.space3; anchors.rightMargin: Theme.space3
        spacing: Theme.space3
        HexAvatar { size: 40; seed: root.convo.avatarSeed }
        ColumnLayout { Layout.fillWidth: true; spacing: 2
            Text { text: root.convo.displayName; color: Theme.text; font.family: Theme.fontFamily
                   font.pixelSize: Theme.titleSize; font.weight: Font.Medium; elide: Text.ElideRight }
            Text { text: root.convo.preview; color: Theme.textDim; font.pixelSize: Theme.labelSize
                   elide: Text.ElideRight; textFormat: Text.PlainText } }
        Text { Layout.alignment: Qt.AlignTop; text: Qt.formatDateTime(..., "h:mm AP")
               color: Theme.textDim; font.pixelSize: Theme.captionSize }
    }
    Rectangle { anchors.bottom: parent.bottom; width: parent.width; height: 1
                color: Theme.border; opacity: 0.5 }
}
```
In DS dialect, the Receiver station row (`xAlisher/receiver-basecamp/src/qml/Main.qml:813-908`)
does the same: a recessed fill, an 8px live dot, name / orange now-playing / grey identity lines,
a round outlined play control that fills on row hover, and hover pre-warming.

### 4.7 Custom switch instead of the stock one, `xAlisher/peers-basecamp/plugins/peers_ui/src/qml/SettingsPanel.qml:68-112`
```qml
component PillSwitch: Item {
    property bool checked: false; signal toggled
    implicitWidth: 44; implicitHeight: 26; opacity: enabled ? 1.0 : 0.4
    Rectangle { id: track; anchors.fill: parent; radius: Theme.radiusPill
        color: sw.checked ? (swHover.hovered ? Theme.accentHover : Theme.accent) : Theme.panel
        border.width: Theme.hairline
        border.color: sw.checked ? (swHover.hovered ? Theme.accentHover : Theme.accent) : Theme.border
        HoverHandler { id: swHover; cursorShape: Qt.PointingHandCursor }
        TapHandler { onTapped: sw.toggled() }
        Rectangle { width: 20; height: 20; radius: 10; anchors.verticalCenter: parent.verticalCenter
            x: sw.checked ? track.width - width - 3 : 3
            color: sw.checked ? Theme.onAccent : Theme.textDim
            Behavior on x { NumberAnimation { duration: 120; easing.type: Easing.OutCubic } } }
    }
}
```
The honest "not available yet" row is at lines 222-291 of the same file: opacity 0.55, a lock
icon, and an outlined pill.

### 4.8 Send button that changes role, `xAlisher/peers-basecamp/plugins/peers_ui/src/qml/Composer.qml:260-290`
```qml
Rectangle {
    Layout.preferredWidth: 44; Layout.preferredHeight: 44; radius: 22
    // Empty input offers the mic, the way Android's composer does; typing turns it back into send.
    readonly property bool acts: root.canSend || root.recording
    color: acts ? (sendHover.hovered ? Theme.accentHover : Theme.accent) : Theme.panel
    HoverHandler { id: sendHover }
    TapHandler { onTapped: root.recording ? root.sendRecord()
                                          : root.canSend ? root.submit() : root.startRecord() }
    PeersIcon { anchors.centerIn: parent; name: parent.acts ? "send" : "mic"; size: 20
                strokeWidth: 2; color: parent.acts ? Theme.onAccent : Theme.textDim }
}
```

### 4.9 Empty state, `xAlisher/peers-basecamp/plugins/peers_ui/src/qml/EmptyState.qml:1-45`
A centred column (max 360 wide) with a 40px Lucide glyph in `textFaint`, a 14px `textDim` title,
and a 12px `textFaint` hint, all centre-aligned and wrapping. In the DS dialect, Docs'
suggestion-tile empty state (`xAlisher/docs-logos/qml/Main.qml:323-367`) turns the empty screen
into clickable starting points whose border goes orange on hover.

### 4.10 Numbered steps with copyable command, `xAlisher/rln-basecamp/src/qml/Main.qml:449-471, 587-616`
```qml
component Step: RowLayout {
    property string number; property string text
    default property alias content: stepBody.data
    spacing: Theme.spacing.small
    LogosText { Layout.alignment: Qt.AlignTop; Layout.preferredWidth: Theme.spacing.large
                text: step.number; color: Theme.palette.textTertiary; font.weight: Theme.typography.weightBold }
    ColumnLayout { id: stepBody; Layout.fillWidth: true; spacing: Theme.spacing.tiny
        LogosText { text: step.text; color: Theme.palette.textSecondary; wrapMode: Text.WordWrap } }
}
Step { number: "1"; text: qsTr("Copy this command:")
    RowLayout {
        LogosText { text: details.cliCommand; font.family: Theme.typography.mono
                    font.pixelSize: Theme.typography.secondaryText; wrapMode: Text.WrapAnywhere }
        LogosCopyButton { Layout.alignment: Qt.AlignTop; value: details.cliCommand } } }
```

### 4.11 Info (i) dialog with sectioned copy, `xAlisher/rln-basecamp/src/qml/Main.qml:329-413`
`LogosInfoButton { title: "What is RLN?" }` contains `InfoSection { heading: "WHAT IS IT"; body: … }`.
Headings are 12px bold `textTertiary` uppercase; bodies are 12px `textSecondary` with `lineHeight:
1.3`. There is a single "Close" button.

### 4.12 Transaction review before signing, `xAlisher/logos-eth-wallet-ui/src/qml/kit/TxReviewDialog.qml:42-158`
DetailRows → fee ("Pricing…"/"—") → nonce → warning "replaces…" → "Transactions to approve"
numbered → note "Nothing is sent until it says yes." → error → `Back · [spinner] · Confirm(Primary)`.
`DetailRow` (`kit/DetailRow.qml:7-33`): label 132px wide in secondary 12px, filler, value
right-aligned and elided (mono when it is an address).

### 4.13 Live player bar with breathing → live transition, `xAlisher/receiver-basecamp/src/qml/Main.qml:961-1062`
The border switches `accent` (live) / `warning` (connecting). The phase glyph breathes (opacity
1↔0.25, scale 1↔1.5, 750 ms InOutSine) until audio is out, then becomes an orange ▶. An 11-bar
orange waveform (`height: 3 + (h-3)*(0.5+0.5*sin(phase*2 - d*0.85))`) shows only while live, and a
round 30px stop button sits on the right.

### 4.14 Responsive dialog actions, `xAlisher/booth-basecamp/radio_ui/qml/RlnMissingDialog.qml:69-94`
```qml
// Side by side, right-aligned; on a phone stacked full width, the main action last.
GridLayout { columns: root.compact ? 1 : 3
    Item { Layout.fillWidth: true; visible: !root.compact }
    LogosButton { Layout.fillWidth: root.compact; text: qsTr("Not now"); onClicked: root.close() }
    LogosButton { Layout.fillWidth: root.compact; text: qsTr("Open RLN Membership")
                  variant: LogosButton.Variant.Primary; onClicked: { root.openRlnAppRequested(); root.close() } } }
```

---

## 5. "Alisher's taste": reviewer rules

Use these as a checklist. Each one is phrased so it can be enforced.

**Colour & surface**
1. The ground is dark greys from tokens (`background` / `backgroundSecondary` / `surface*`), never
   raw hex in DS apps. A custom brand skin (Peers) is allowed only via a single token file with
   cited values.
2. Each view has **one** saturated accent (orange `primary` `#ED7B58` in DS, `#FF5000` in Peers),
   reserved for the main action, links, the selected/active marker and "the current thing". If
   orange appears on more than ~3 kinds of element, push back.
3. Green/amber/red/grey are **state only**: success = healthy/live, warning = in progress or
   riskier choice, error = needs action/destructive, textSecondary = neutral or waiting.
4. Use 3–4 levels of grey text deliberately: title `text`, explanation `textSecondary`, metadata
   and section labels `textTertiary`, empty or idle `textMuted`.
5. Text on an accent fill is white and semibold or bold, never black.

**Buttons**
6. **Reject a screen whose primary action is the default grey/outlined pill.** Exactly one
   `Variant.Primary` (or filled-accent custom) button per view or dialog. Cancel/back is secondary
   and sits on the left (or first when stacked); the main action sits on the right (last).
7. Button labels are outcome verbs ("Go live", "Open RLN Membership", "Send this", "Resend with
   current fees"), never "OK", "Submit" or "Yes" where a verb fits. Use a gerund plus "…" while busy,
   a trailing "…" when another step follows, and keep the width stable across label swaps.
8. A disabled primary shows the reason right under it. A control that would do nothing is
   replaced by an honest "not available yet" pill.
9. Destructive actions are red text with a red icon in menus (last item), a red-bordered danger
   card, or a typed-confirmation field (`Type ERASE to confirm`) for anything irreversible.

**Pickers & inputs**
10. **No bare grey ComboBox for 2–5 options.** Use a segmented row of buttons (selected = Primary),
    radio rows with a "Recommended" badge and an (i) for pros/cons, or toggles. A ComboBox is OK
    only when its options are full consequence-phrases ("Hide my IP (Tor)") **and** a hint line
    beneath explains the selected option (amber when it's the riskier one).
11. A rich picker (accounts, wallets, stations) renders a multi-line identity in both the closed
    state and the rows (name, mono short id plus copy, provenance, chips), with hover = `surface`,
    a pointing-hand cursor, and disabled rows at 0.5 opacity.
12. Every field has a label above it (12px secondary) or a placeholder that teaches ("Max fee (wei
    per gas, suggested 123)", "Peer address"). Focus shows the accent border. Validation messages
    name the rule ("A Logos Blockchain address is 64 hex characters.").
13. Secrets: masked with `passwordMaskDelay = 0`, sensitive input hints, cleared on close, shown
    once. Recovery phrases go in a numbered word grid.

**Status, lists, cards**
14. Status = outlined uppercase tinted `LogosBadge` (or a coloured dot plus label pill), right-aligned
    in the header or the card title row. One badge per independent subsystem (network / Tor /
    player). Never plain grey "Status: OK" text.
15. In-flight states **breathe** (opacity pulse ~550–750 ms) or use a small spinner next to the
    label. No indeterminate spinner without a sentence saying what is happening.
16. Cards: `backgroundSecondary`, 1px border, large radius, 16px padding, a title-plus-badge row, then a
    tertiary purpose line, then the state title, then a detail sentence. Rows inside a panel are
    recessed and lift on hover; the selected row gets an accent edge or fill.
17. Machine values (addresses, hex, commands, logs) are monospace, middle-elided for display, and
    always one click to copy (a copy icon beside the value). Commands meant to be copied are
    shown in full.
18. Use identity visuals where identity matters: an identicon, or a 3-word fingerprint in green.

**Empty / loading / error**
19. Empty states are never blank: an icon, a title, and a hint that says what to do next, and ideally
    something useful (your own address, clickable suggestions, a "+ Add" path).
20. Loading states say what is being checked and how long it takes ("Checking the messaging
    node… This takes a few seconds."). Show nothing half-baked before the first read.
21. Never assert what you don't know: "—" not 0, "Not confirmed" not "Not sent", no "none found"
    before the network is up, no "Synchronized" without an agreeing source. Show freshness
    ("Checked at hh:mm:ss. Checks again every 10 seconds.").
22. Degraded is not failed: queue and say so ("N saved — will send when messaging is ready.") in
    an accent-bordered banner.

**Copy & disclosure**
23. Every screen has a one-sentence purpose under its H1. Every option or row has a one-sentence
    "what this means for you" line. Use plain words and short sentences; explain jargon once in an
    (i) dialog (WHAT IS IT / WHY IT MATTERS / HOW YOU GET ONE / DOCS).
24. Structure problems as **why → numbered steps → what happens next**. Fold raw values under
    "Details: …" and rare settings under "▸ Advanced".
25. Security-sensitive actions get a review screen listing what leaves, to whom, on which network,
    the max cost and each call, plus a reassurance line ("Nothing is sent until it says yes.").
    Read-only apps say they are read-only.
26. Honest framing beats marketing: "IP hidden by Tor" (not "Anonymous") when a persistent key
    exists. "Balances verified" (not "Verified").

**Layout & craft**
27. Use a centred max-width column (`Theme.layouts.form.maximumWidth`, `Theme.pageMargin`), and
    responsive switches at phone width (1 column, labels above values, stacked dialog buttons with
    the main action last).
28. Nothing jumps: fixed slots for animated text, measured widths for busy labels, `elide` on
    every single-line label, `implicitHeight` in layouts.
29. Icons are vector (Lucide), state-tinted, consistent stroke, never emoji-as-icon. Hover gives a
    pointing-hand cursor and a visible fill or border change (often an accent border).
30. Motion is small and purposeful: 120 ms colour/thumb, 200 ms height, a breathing pulse for
    waiting, and decoration only while something is genuinely happening (the waveform only while
    audio plays).

**Spec writing (for agents producing specs)**
31. A spec lists every state with the exact words the person sees and what they should do
    (`| State | What the person sees | What to do |`), plus a flowchart. It cites exact tokens
    (`Theme.palette.warning`) or hex with `file:line`. It includes a "deliberately absent / non-goals"
    section and real screenshots per state.
