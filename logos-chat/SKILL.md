---
name: logos-chat
description: "Add Logos Chat (chat_module, e2e-encrypted 1:1 and MLS group conversations over Logos Delivery) to another Basecamp app — a chat beside a document, a repository, a game, a budget — instead of building messaging yourself. Use when an app should open or keep a group chat for a set of people it already knows (maintainers of a repo, members of a space), when binding an app's own identity (a DID, a signing key) to a chat address, when handing a chat group to another app, or when a chat integration 'sends but nobody receives', 'shows Error on first open', or 'worked yesterday, can't send after restart'. Covers: the official consumer guide and what it leaves out; one chat account per Basecamp, shared with the Chat app; reconciling a group from an external member list (who creates it, the two-minute add, one pending add, history_only after a restart, no removal); binding identities with signed statements; the shared RLN quota and silent BudgetExhausted; the first createNode decides the node; the per-IP connection limit; the chat.group.open intent and ContentFrames (both experimental); and a two-session test rig."
---

# Logos Chat inside another app

`chat_module` is Logos's end-to-end-encrypted chat: 1:1 conversations and MLS groups, carried by
`delivery_module`, with an account address per installation. An app that needs people to talk —
the maintainers of a repository, the members of a shared space — should **call `chat_module`**, not
build its own messaging on raw Delivery topics. The user then sees the same conversations in the
Chat app, keeps one identity, and gets encryption, membership and history for free.

This skill is about **integrating** it. The module's own API is documented upstream and is not
repeated here; read it first:

- **Consumer guide** (C++ module, `modules().chat_module`, events, typed records):
  `https://docs.logos.co/messaging/chat-module/build-logos-module-that-uses-chat-module-api`
  (source: `logos-co/logos-docs`, `docs/messaging/chat-module/build-logos-module-that-uses-chat-module-api.md`).
  It is written for a Qt UI module with a backend; a `universal` core gets a different call
  surface (§2).
- **API contract**: `rust-lib/chat_module.lidl` in `logos-co/logos-chat-module` (the doc comments
  *are* the reference; the rendered version is on the repo's GitHub Pages).
- **Worked group example**: `doctests/chat-module-group.test.yaml` in the same repo (three headless
  instances, create → add → send → read back).

Everything below is what those leave out, learned by putting chat into a second app *(as of
2026-12-18, chat_module 0.4.1, Basecamp 0.4.2, logos.test)*.

## 1. One account per Basecamp, shared with the Chat app

A module is a singleton in its host. Your app does not get its own chat account: it drives **the
same `chat_module` the Chat app drives**, so

- your conversations appear in the Chat app's list, and the user's other conversations appear in
  `list_conversations()` for you. Filter to your own (see §3), and never show or touch the rest;
- `init()` while already initialised succeeds and **ignores your config**. Call it anyway (the Chat
  app may not have been opened yet), then wait for `delivery_state_changed` → `"online"`;
- **never call `shutdown()`**: it ends the installation for every app, and the next `init()` turns
  every conversation `history_only` (see §3.4);
- the address `get_address()` returns is the *user's* chat address, not your app's. Treat it as
  personal data; publish it only where the user asked.

### Dependencies and build

- **Five packages, on every network.** `chat_module` needs `delivery_module`, and `delivery_module`
  0.4.x does not load without `rln_module`, `rln_lez_module` and
  `membership_allocation_client_module`, even on `logos.dev` where RLN is off. If any is missing,
  chat doesn't load and your calls fail as "not reachable". Released `.lgx` files for all five are
  on the `logos-co/logos-modules-release` GitHub releases (the chat repo's own release has no
  assets); the chat flake also re-exports them (`.#delivery_module-lgx`, `.#rln_module-lgx`, …).
  **Plus `libp2p_module` with delivery 0.4.2:** installing Chat Module from the Basecamp catalog
  lists it as *optional*, but delivery 0.4.2 won't start without it (`START_NODE failed …
  libp2p_module is not available`; chat stays "offline"). Install it *(as of 2026-12-18)*.
- **Basecamp 0.4.x refuses a local `.lgx` that uses a Logos package name but isn't Logos-signed**
  ("This can't be installed"). Install chat and its dependencies from the catalog; only your own
  packages go in through *Install Local Package*.
- **Flake inputs**: take `delivery_module` from chat's own input so the two can't drift:
  ```nix
  chat_module.url = "github:logos-co/logos-chat-module/v0.4.1";
  logos-delivery-module.follows = "chat_module/logos-delivery-module";
  # and in the builder call:  flakeInputs = { delivery_module = logos-delivery-module; } // inputs;
  ```
  plus `chat_module` and `delivery_module` in `metadata.json` `dependencies`.
- **Use the Logos binary cache** or adding the chat input compiles its whole tree from source
  (hours, and gigabytes of disk). The chat flake's `nixConfig` names it; a plain `nix build` from
  another flake doesn't inherit it, so pass it:
  `--option extra-substituters https://cache.nix.logos.co/public --option extra-trusted-public-keys public:zaDAOkd+E3cQyFm9J7qejQYd9HoLJc1SJvnk68hNWeI=`.
- **Builder version.** You don't have to move your module to the builder chat was built with: a
  module on builder 0.3.0 called chat 0.4.1 fine under `logosctl` 0.4.0 and in Basecamp 0.4.2
  *(as of 2026-12-18)*. Version numbers you'll see: *Testnet v0.4.0* is the
  network/docs release, Basecamp 0.4.x the app, builder 0.3.x/0.4.x the module SDK. Match the
  builder to the Basecamp your users run when you can.

## 2. Calling it from your core module

The consumer guide covers the calls. The traps it doesn't:

- **A `universal` (Qt-free) core gets std types, not the guide's Qt ones.** The generated
  `ChatModule` there takes `std::string`/`std::vector`, records with `std::optional` fields, returns
  `StdLogosResult{success, value (JSON), error}`, and every call takes a trailing
  `logos::CallError* err, int timeout_ms` (plus `…Async` variants); subscriptions are
  `onMembers_changed(cb)` etc. returning a handle. The guide's snippets don't compile there; read the
  generated `chat_module_api.h` in your build for the exact signatures.
  ```cpp
  logos::CallError e;
  auto r = ctx.modules().chat_module.add_group_members(convo, addrs, &e, 10000);
  if (!e.ok()) { /* not reachable / timed out */ } else if (!r.success) { /* refused: r.error */ }
  ```
- **Tell "chat isn't there" from "a call failed".** `health(&e, t)` with `e.ok()` is a cheap
  reachability probe: false or an error means chat_module isn't installed/loaded (show "chat
  unavailable"); a `CallError` on a real call is transport; `success == false` is chat refusing.
- **The first calls after load can be refused.** On Basecamp 0.4.2 a module's first cross-module
  calls sometimes fail while the host hands out its token (`logos-basecamp#558`); users see the Chat
  app show "Error" until they reopen the tab. Deferring does not help; retrying does. A core without
  Qt has no `QTimer`: **initialise and subscribe lazily on the first real call** (the view's first
  poll), retry on every later pass, and mark the subscription done only when every subscribe call
  returned a valid handle.
- **Event callbacks can arrive while your own chat call is in flight.** Don't take your core's main
  lock in a callback (it can deadlock against a synchronous call holding it), and don't call chat
  from it (no `list_conversations`/`get_messages`/`status`: that stalls until the IPC timeout).
  **Flag and drain**: the callback sets a flag under a small separate mutex; the next pass of your
  loop reads the flags and does the work. Make the loop correct without events (it re-reads state
  every pass); events only make it prompt.
- **Put chat behind a port.** Your unit-test build has no generated SDK (`logos_sdk.h`). One
  interface (`health/init/list/create/add/send…`), one real implementation compiled only into the
  plugin, one fake for tests. It is also what makes the reconcile loop (§3.2) testable.
- **Views never block on chat.** The QML view asks your core module and renders what it holds;
  chat work (`init`, adds, sends) runs in the core and reports by event. A view that calls
  `logos.callModule("chat_module", …)` synchronously freezes Basecamp for the length of the call.
- **Render peer text as plain text.** Message content, group names and display names are written by
  other people. Use `Text.PlainText`; never `RichText`/`StyledText` with peer input.
- **Show who sent it by something they can't pick.** Display names are self-chosen and public.
  Show them beside an identity you verified (§4) or the address, never instead of it.

## 3. A group that follows an external member list

The common shape: your app already knows who belongs (a repository's maintainers, a space's
members) and wants one group for them, created and kept in step automatically. Chat's group model
has properties that decide how you build this:

| Fact *(chat_module 0.4.1)* | Consequence for the app |
|---|---|
| `create_group_conversation(name, desc)` makes a group with **you as the only member**; name and desc are shared and can't be edited | Anyone can create a group with any name. A name is a label, never proof of which group is "the" one |
| `add_group_members(convo, [addresses])` is **applied about two minutes later**; the invitee sees the group only then | A join takes minutes, not seconds. Show "inviting…" from the roster's `pending` flag; don't spin |
| **One pending add per installation**; a concurrent add from another member for the same epoch **drops the whole add** | Batch every missing address into one call. Re-check the roster after `members_changed` and retry what was dropped |
| Any member can add; **nobody can be removed** | Losing a role in your app does not remove someone from the chat. If that matters, start a new group and record it (below) |
| Every member sees the **same `convo_id`** | The id is the stable handle: record it where the other members can find it |
| A restart makes a **new installation**; earlier conversations read back `history_only` — readable, but no sending or inviting until a member re-invites the address | "Can't send after restart" is expected. Re-inviting is part of the reconcile loop, not an edge case |

### 3.1 Record the group, don't search for it

Put the group's `convo_id` in the same place the member list lives, signed the same way (a
repository's signed identity document, a space's settings, a hub's record). Every app then joins the
recorded group instead of guessing by name, and two members opening the app at once can't leave you
with two groups for long.

### 3.2 The reconcile loop

Run it when the app opens a space, when the member list changes, and after `members_changed` or
`conversation_created`:

1. **Wait for `online`.**
2. **Find the recorded group** in `list_conversations()` by `convo_id`.
   - **Held and live:** compute `wanted = members' verified chat addresses − list_group_members()`;
     if non-empty and no add of yours is pending, `add_group_members(convo, wanted)` once.
     **Also re-add *all* wanted addresses periodically** (every ~10 min) even when nothing looks
     missing; see the next case for why. An add naming only current members succeeds and costs
     nothing when nobody restarted.
   - **Held but `history_only`:** you can't send or add. Show "waiting for another member to
     re-invite you". The roster lists members by **account** address, and your old installation
     still holds yours, so to the others you never look missing: `wanted − roster` stays empty and
     nobody re-invites you on diff alone. The periodic re-add of everyone is what brings you back:
     chat resolves the account's current installation and invites it, about two minutes later
     *(verified live, chat_module 0.4.1, 2026-12-18)*. So **a restarted member is back only if some
     other member's app runs the loop**; if the loop runs only while a view is open, say so.
   - **Recorded but not held:** you haven't been invited yet. Wait for `conversation_created` with
     that id. **Do not create a new group.**
   - **Nothing recorded:** only a member allowed to write the record creates the group, adds the
     others, and writes the `convo_id` back. If two do it at once, the record decides which group
     wins; the other creator re-points to it (and may say so in the losing group).
3. **Ignore groups you didn't record.** Someone can invite the user into a group named after your
   space; the record, not the name, says which one is yours.

### 3.3 Mark which conversations are yours

Keep `space → convo_id` in your own core's state, so the app lists only its groups from
`list_conversations()`. A recognisable group name (`"<space> maintainers"`) helps a human in the
Chat app but is not the key.

### 3.4 Restarts

Each `init()` endorses a new installation of the same account; the account log has room for a few
thousand of them, fewer with display-name changes. Don't call `init()` in a loop, and don't reset the
module to "fix" a stuck state: it makes every group `history_only` until someone re-invites you.

## 4. Binding your app's identity to a chat address

Your app has its own identity (a DID, an ed25519 signing key, a wallet); chat has an account address.
Nothing in chat links the two. To let members trust that address X belongs to identity Y:

1. **Y signs a statement** with its own key. Name everything the signature must pin, so it can't be
   replayed elsewhere:
   ```json
   {"v":1,"type":"<ns>.address","by":"<Y's id>","scope":"<app/space id>","chat":"<address>","at":<ms>}
   ```
   `type` stops an address statement being passed off as another kind your app signs with the same
   key (a group record, §3.1 — sign that too, with its own `type`); `scope` stops one copied from
   another space; `by` binds it to the signer. Build the signed bytes yourself (sorted keys, no
   whitespace, fixed number format) rather than trusting a serializer's output to be stable.
2. **Publish it where members already look**: next to the member list, in the same record if the
   platform has one (a repository's identity document payload, a space settings object).
3. **Every client verifies** the signature against Y's key, that `by` is a current member, `scope`
   is this space, `v`/`type` are known and `at` isn't in the future, before adding the address to
   `wanted`. An address with no valid statement is never invited.
4. **Rotation and rollback**: a later `at` replaces the earlier one. Keep a **high-water mark per
   signer**: never accept a statement older than the newest you've seen from them, or an old,
   still-validly-signed address can be brought back.

**When the shared record needs a quorum.** Some platforms adopt a change to the signed record only
once several members accept it (a repository identity document revised under a delegate majority is
the typical case). Then nobody's statement lands alone, and a member's second proposal may be refused
while their first is pending. What works:
- **read pending revisions too**: safe *only because each entry is signed by its owner*, so a pending
  revision can't forge someone else's address;
- **write by merging** the current entries, withdrawing your own earlier pending proposal, then
  proposing;
- **offer "accept"** for another member's revision when it changes nothing but the chat entries
  (check that before accepting).

This is a stopgap: a Logos account layer that binds identities across apps would replace it.
Keep the statement format your own and versioned, so it can be retired cleanly.

## 5. The network underneath

Chat inherits every Delivery constraint, and integrators hit them first:

- **RLN quota is per node, shared by every app.** On `logos.test` each send needs an RLN proof, and
  one membership's quota is spent by *all* modules on that Basecamp. When it runs out, Delivery logs
  `Failed to attach RLN proof: BudgetExhausted` and the send is dropped; `send_message` still
  returned success. Keep chat traffic human-sized; never use a chat group as a high-rate data
  channel. See `logos-rln-budget`.
- **No membership, no sending.** A fresh Basecamp without an RLN membership receives but can't send.
  Check this first when "my messages never arrive" on one side only.
- **The first module to create the Delivery node decides its config.** `status().delivery_adopted`
  tells you someone else did; your `delivery_preset` was ignored. All participants must be on the
  same preset (`logos.test` vs `logos.dev`).
- **Several machines behind one public IP** (an office, a mesh VPN exit) can hit the fleet's
  per-IP connection limit; delivery gets slow and bursty or drops. Test from separate networks, or
  give the nodes an entry node of your own without that limit.
- **`init()` needs the contact registry.** The first and every later `init` publishes to
  `https://devnet.chat-kc.logos.co` (or `LOGOS_CHAT_CONTACT_REGISTRY_URL`); when it's unreachable
  `init` fails. Show "chat unavailable, retrying" and retry with backoff; don't loop `init` fast
  (each successful one is a new installation, §3.4).
- **Membership changes and first messages are slow**: two minutes per add, plus delivery time.
  Budget minutes in tests, and tell users.

## 6. Handing a group to another app (experimental)

Two pieces exist in test builds only *(as of 2026-12-18; not in released Chat or Basecamp)*.
Build on them only if you control both sides, and check upstream status first:

- **The `chat.group.open` intent.** The Chat app (test build) asks Basecamp, via
  `logos.request("chat.group.open", {convo_id, chat_module, title}, cb)`, for an app that adopts
  a group; the app declares `"provides": [{"intent": "chat.group.open", "handoff": true}]` and
  answers with its own result. Callers see `{ok, data, error}` with errors such as `unavailable`,
  `cancelled`, `timeout`. The point: Chat depends on no app, and any app can adopt a group.
- **ContentFrames (LIP 240) in a conversation.** A proposal adds `send_frame(convo_id, domain_id,
  tag, payload_b64)` and a `frame_received` event so apps can send typed, non-text payloads through
  a group without showing them as messages (`logos-chat-module#127`). Until it lands, stock
  `chat_module` carries **text only**. A text message with an app prefix works, but every member's
  Chat app shows it as text, and it counts against the RLN quota like any message.

## 7. Testing it

- **Unit-test the decision, not the network.** Write the reconcile step as a pure function
  `decide(facts) -> (state, action)` (facts: online?, is member?, my address published?, recorded
  id, held conversations, roster, pending add, last refresh) and test it table-driven over every
  case in §3.2. Drive the orchestrator against a fake chat port (§2): A creates and records, B joins
  without creating, a failed record write is retried without a second group, a lost creation race
  defers to the record, a refused first call is retried, a restarted member is re-added.
- **Statement tests**: forged signature, other scope, non-member signer, wrong `type`, unknown `v`,
  future `at`, older-than-seen: all refused.
- **Two live instances, headless.** Two `logosctl` sessions (see `logos-headless-logosctl`), each
  with all five packages from §1 plus your core, on `logos.dev` (no RLN) for logic, `logos.test`
  with memberships for the real thing. What the rig needs that is easy to miss:
  - **per-session app state** (your app's own home/profile dir), passed in through the daemon's
    environment, so the two instances are really two users;
  - **a way to pick the chat network** from your app (e.g. an env var your core passes as
    `delivery_preset`), because whoever calls `init` first decides (§5);
  - **replicating your app's own record between the sessions** by hand if your platform's sync
    isn't running in the rig (copy or fetch it between the two homes);
  - poll your core's state with `logosctl call`, with budgets sized in minutes.
- **Prove the whole loop**: no record → open on A (creates and records) → open on B (joins, doesn't
  create) → messages both ways → restart B (`history_only`, A still "ready") → A's periodic re-add
  brings B back → B can send. Measured *(chat_module 0.4.1, logos.dev, 2026-12-18)*: an add is
  applied ~2 min after the call; a restarted member is back ~2 min after the re-add.
- **Logs**: `chat_module.get_log_path()`; the Delivery log shows RLN and peer problems
  (`BudgetExhausted`, peer counts) that chat never reports.

## Checklist

- [ ] Read the consumer guide and the LIDL for the version your users run.
- [ ] `init()` then wait for `online`; never `shutdown()`; retry refused first calls.
- [ ] No synchronous chat calls in event handlers or views; peer text rendered as plain text.
- [ ] Group recorded by `convo_id` beside the signed member list; never chosen by name.
- [ ] All five packages installed (chat, delivery, 3× RLN); Logos nix cache configured.
- [ ] Chat behind a port; `health()` for "unavailable"; lazy init/subscribe with retry; flag-and-drain events.
- [ ] Reconcile loop: one batched add, retry after `members_changed`, periodic re-add of everyone,
      never create when a group is recorded.
- [ ] Every invited address backed by a verified statement (signer, type, scope, version, high-water mark).
- [ ] Chat traffic human-sized; RLN membership present; same preset everywhere.
- [ ] Experimental pieces (intent, frames) flagged as such in your docs.
