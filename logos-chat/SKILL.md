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
  docs.logos.co → Messaging → Chat module → *Build a Logos module that uses the Chat module API*.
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

Declare the dependency like any module dependency (`chat_module` and `delivery_module` in
`metadata.json` and the flake inputs, per the consumer guide), and match the versions your users run.

## 2. Calling it from your core module

The consumer guide covers the calls. The traps it doesn't:

- **The first calls after load can be refused.** On Basecamp 0.4.2 a module's first cross-module
  calls sometimes fail while the host hands out its token (`logos-basecamp#558`); users see the Chat
  app show "Error" until they reopen the tab. Retry a refused first call after ~1 s, a few times,
  rather than failing the screen. Deferring the call does not help; retrying does.
- **No synchronous reads inside an event handler.** Calling `list_conversations`,
  `get_messages` or `status` from inside a `chat_module` event callback stalls until the IPC timeout.
  Note what changed and read on the next event-loop turn.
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
   - **Held but `history_only`:** you can't send or add. Show "waiting for another member to
     re-invite you"; any live member's loop re-adds you, because your address is in `wanted` again
     *(verify on your chat_module version that re-adding an address whose old installation is a
     member invites the new one)*.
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

1. **Y signs a statement** with its own key: `{"chat": "<address>", "for": "<app or space id>",
   "at": <time>}`, canonical JSON, signature by Y's key.
2. **Publish it where members already look**: next to the member list, in the same signed record if
   the platform has one (a repository identity document's extra payload, a space settings object).
3. **Every client verifies** the signature against Y's key *and* that Y is a current member, before
   adding the address to `wanted`. An address with no valid statement is never invited.
4. **Rotation**: a new statement with a later `at` replaces the old one; the old address is no longer
   wanted (but stays in the group; see "nobody can be removed").

This is a stopgap: a Logos account layer that binds identities across apps would replace it.
Keep the statement format your own, versioned (`"v":1`), so it can be retired cleanly.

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

- **Two sessions, two accounts.** Two Basecamp instances with separate `HOME`s, or two `logosctl`
  sessions (see `logos-headless-logosctl`), each with its own RLN membership on `logos.test`, or
  both on `logos.dev` (no RLN) for logic tests.
- **Script the slow parts**: drive `create_group_conversation` / `add_group_members` headless with
  `logosctl call chat_module …` and poll `list_conversations` / `list_group_members`; the upstream
  group doctest has working poll loops sized for the two-minute add.
- **Prove the reconcile loop**: start with no record; open on A (creates and records); open on B
  (joins, doesn't create); restart A (`history_only`, then re-invited by B); add a third member to the
  list (invited within minutes); open with a forged statement (never invited).
- **Logs**: `chat_module.get_log_path()`; the Delivery log shows RLN and peer problems
  (`BudgetExhausted`, peer counts) that chat never reports.

## Checklist

- [ ] Read the consumer guide and the LIDL for the version your users run.
- [ ] `init()` then wait for `online`; never `shutdown()`; retry refused first calls.
- [ ] No synchronous chat calls in event handlers or views; peer text rendered as plain text.
- [ ] Group recorded by `convo_id` beside the signed member list; never chosen by name.
- [ ] Reconcile loop: one batched add, retry after `members_changed`, re-invite after restarts,
      never create when a group is recorded.
- [ ] Every invited address backed by a verified signed statement from a current member.
- [ ] Chat traffic human-sized; RLN membership present; same preset everywhere.
- [ ] Experimental pieces (intent, frames) flagged as such in your docs.
