---
title: Super agent
subject: Super agent
layer: concept
file: 21 Super agent
harness_tag: 731539ee
---
## Super agent: what it is

The Super agent is a view of the board and a chat that goes with it. The view is a queue of everything that waits for the person across all open tasks, each item a short message with the board's own buttons. The chat is one Copilot conversation with a custom agent called `super` (Claude Haiku 5.5, tools `read` and `search`, no subagents), in which the person says in their own words what they want for any number of tasks {src:.github/agents/super.agent.md#L1-L8}. The agent judges what the words mean and writes proposals. The board, not the agent, then presses the buttons the typed words asked for, shows each press and lets the person undo it. What needs a typed code, a decision only the person may make, or a new task stays a card that only the person presses {src:.harness/engine/modules/task/superexec.py#L1-L16}.

The chat itself stays read only: it has no write tool and the gate refuses every call that is not a read {src:.harness/engine/modules/gate/superagent.py#L78-L89}. The view solves the attention problem when several tasks run at once: what needs the person, in what order, and a way to say "approve A, pause B" without opening each task page. It is not the board's default (the board opens on Lobby or List, and the pick is not remembered) and exists only on a board served by `harness task board` {src:.harness/engine/modules/task/web/board.js#L710-L715}.

## Super agent: what the view shows

The queue, the avatars and the header counts are built by code from the rows the board already computes, with no model and no Credits {src:.harness/engine/modules/task/superview.py#L1-L16}. Each open task that waits for the person gives at most one item. Items sit in three groups, longest wait first inside each: what stops running work (a tool confirmation, a question, a held outside call, a stopped autorun, a chat in error or stuck), then decisions (requirement, plan, write-back, checks, recovery, delivery), then the rest. A closed or paused task gives none {src:.harness/engine/modules/task/superview.py#L24-L26}.

- **Error, stuck, aging.** An error item offers Try again when the chat can be resumed. A stuck item (a running chat whose log was quiet for `board.stuck_seconds`, 600 by default) offers Steer and Stop. An item that waited `board.age_up_seconds` (900 by default) moves up one group {src:.harness/engine/modules/task/superfacts.py#L1-L10} {src:.harness/engine/modules/task/superview.py#L81-L90}.
- **Cards.** A held call shows its command with passwords masked; View opens the same window as the task page and counts as seen before Approve works. "Accept and close" counts ten seconds in the page. Every button is the board's own, with the same endpoint and code field. A settled item goes to a folded "Done (n)" row {src:.harness/engine/modules/task/web/super.js#L1-L14}.
- **What a task said.** When a task stops, delivers or is cancelled, its card shows two lines of the agent's last words, taken once the turn has ended. The whole message becomes a line of the task's thread in the chat, kept in the day's history; "Reply in chat" opens the thread with the input ready. There is no reply box on the card {src:.harness/engine/modules/task/boardtopics.py#L60-L73}.
- **Avatars and closed tasks.** One avatar for each open task; a click shows only its messages; a right click on a working task gives Steer and Stop. "Closed (n)" lists every closed task the board lists (50 by default) {src:.harness/engine/modules/task/web/super.js#L252-L301}.
- **Previews and the robot.** Under an approval the view shows a short look at the plan, requirement, changes or delivery {src:.harness/engine/modules/task/superpreview.py#L1-L16}. The served board gives the view a still stand-in, so no robot flies.

## Super agent: where typed words go

Typed words go straight to a task when one task's avatar is picked or the words start with `@name` (a closed task can be named). Otherwise they go to the super agent {src:.harness/engine/modules/task/web/super.js#L1901-L1911}.

- **To a task:** through `/api/super/send` to that task's own chat, not through the super agent and without the super chat's Credits (10,000 characters at most). A chat that waits for the answer to its own question receives the words in place of the answer; a paused task is refused; a task with no chat gets a new one; a closed task gets a new chat that opens it again, or, with independent checks above 0, runs the checks after the close {src:.harness/engine/modules/task/superdirect.py#L1-L20}.
- **To the super agent:** an `ask` turn (1,000 characters at most). Words typed while a turn runs wait in a queue of 5 sentences and go out together as one next turn; each can be taken back {src:.harness/engine/modules/task/superbrain.py#L1-L8}.
- **Buttons:** "What's next?" is an ordinary ask. "Sum up today" asks for a summary turn and Report for a report turn; both are refused while a turn runs, never queued, and nothing asks for them by itself. `/redo` corrects a change the agent made to its home {src:.harness/engine/modules/task/superbrain.py#L785-L815}.

Every call that sends or presses needs the paired browser; the reads do not {src:.harness/engine/modules/task/boardserve.py#L3652-L3658}.

## Super agent: how one typed question is answered

Code first checks that VS Code is linked, that the extension that judges the chat's calls is there, that today's spend is under the limit and that no turn runs {src:.harness/engine/modules/task/superbrain.py#L850-L859} {src:.harness/engine/modules/task/vslink.py#L2083-L2085}. Then it writes the message: `/harness-super`, a digest of the open tasks (2,000 characters at most), a brief for each task the words name and for the task that waits longest, a line of candidate tasks, the stable block of the agent's home, the last three exchanges when the chat is new, and the person's words {src:.harness/engine/modules/task/superbrain.py#L882-L886}. The board sends it to the day's chat in Copilot's default approval mode: no board chat runs on Allow all {src:.harness/engine/modules/task/superbrain.py#L42-L46}. The agent answers in at most 100 words and may end with a block of proposals and a block that changes its home; it may read a task's `TASK.md`, `LOG.md` and `QUESTIONS.md` itself, three files at most {src:.github/agents/super.agent.md#L16-L23}. The board reads the answer back, checks each proposal against the rows of that moment, presses what it may, and shows the answer with a ◇ whose tip says it is the agent's judgment, not a fact read by the board {src:.harness/engine/core/messages.en.json#L2277}.

## Super agent: what the board presses itself

For each proposal of a finished `ask` turn, code answers `do` (the board presses), `card` (the person presses), `wait` or `no`. The rule: code checks facts only; the agent judges what the person meant; the person undoes a mistake. Code does not read the person's words for meaning {src:.harness/engine/modules/task/superexec.py#L1-L16}.

- **The board may press 18 things:** send, reopen, steer, stop, pause, resume, close, archive, accept, autorun off, review set, retry, compact, rename, task link, dismiss action, save report, and follow. Everything else is a card: approve plan, confirm requirement, approve write-back, approve a held call, recover, review extend, waive and dismiss, autorun on, task allow, a new task {src:.harness/engine/modules/task/superexec.py#L26-L27}.
- **Facts that turn a press into a card:** the turn is not an `ask`; a send asking for a new chat while the task has one; held calls on accept or close; steps left on close; no remembered archive folder; a reopen that would start a new round; pause of a working task; the browser is not paired {src:.harness/engine/modules/task/superexec.py#L166-L204}.
- **Order and limits:** steps of one task run in order; the same item twice is pressed once; a failed step stops its task's later steps; at most 12 calls a run {src:.harness/engine/modules/task/superrun.py#L1-L20}.
- **Whose press:** the board presses with the pairing token of the browser that typed the words, kept in memory only; a turn found after a restart has none, so nothing is pressed for it. The board's record says the super agent made the press; the agent instructions count it as the person's own press {src:.github/instructions/agents.instructions.md#L45-L47}.

## Super agent: undo, redo and the ten-second hold

A send, a steer, a reopen that carries text and an archive wait ten seconds before the board makes them; Undo before the end cancels the press and nothing happens. A restart of the board expires held presses without pressing them {src:.harness/engine/modules/task/superrun.py#L44-L45}. After a press, Undo presses the reverse as the person's own press, with no Credits, and Redo presses the original again. Undo exists for pause, resume, close and accept (a reopen, only in the same round), rename, review set, task link and follow; autorun off is taken back with the Start form and its typed code. Stop, retry, compact, dismiss action and save report have no reverse; a message that went out cannot be taken back; an archive that ran has no restore {src:.harness/engine/modules/task/superundo.py#L1-L13}. Before any press the board writes a journal line and one more when it ends; a press with no first line is not made, and a press with a line is never made twice {src:.harness/engine/modules/task/superrun.py#L10-L20}.

## Super agent: proposal cards

A proposal the board does not press shows as a card headed "The agent proposes. Nothing happens until you press." {src:.harness/engine/core/messages.en.json#L2300}. The agent writes at most 12 items; the board judges each against the live rows, again at every refresh. A proposal that fails a check shows its reason and no button; when the board decided not to press, the card says why in one line {src:.harness/engine/modules/task/superact.py#L1-L9}. Seven kinds, the first six in the agent file's list and `routine` further down {src:.github/agents/super.agent.md#L38-L44} {src:.github/agents/super.agent.md#L87}:

- **action:** one of 30 board actions, which the board must offer now; `autorun on` may carry the Credits and model the person said and opens the Start form filled in {src:.harness/engine/modules/task/superact.py#L26-L28}.
- **send:** the agent fills `goal`, `scope` and `done` (600 characters each); the board builds the message from the template of the task's kind and pastes the person's own words at the end. A paused task is resumed first, a task with no chat gets one {src:.harness/engine/modules/task/superact.py#L190-L244}.
- **reopen, new, pick, follow, routine:** a closed task opened again or checked; the New task window filled in; up to three candidate tasks when the words name none; "tell me when A finishes"; a learned routine {src:.harness/engine/modules/task/superact.py#L247-L338}.

## Super agent: notes, report turn and stop summary

**Notes.** When a task begins to wait, errors, gets stuck, delivers, or ends a turn after the super agent sent it a message, code writes one note with the task's own words, once, with no model and no Credits {src:.harness/engine/modules/task/supernotes.py#L1-L26}. **Report turn.** The Report button asks for a progress report of up to 8 tasks that have a brief; nothing is pressed for it {src:.harness/engine/modules/task/superbrain.py#L792-L834}. **Stop summary.** A switch in the agent's home, off by default and costing Credits, makes the agent write one sentence about a task that just stopped; stops are collected for 30 seconds and sent as one turn of 5 tasks at most {src:.harness/engine/modules/task/superstops.py#L1-L12}.

## Super agent: accounts, the daily limit and the recharge

The super chat spends at most `super.daily_credits` Credits a local day (50 by default; `0` refuses every turn) {src:.harness/policies/task.json#L25-L27}. The spend is the larger of the usage of the ended turns and the usage in the chat's events file; a battery shows what is left; at the limit the board sends the chat nothing new, while notes, messages and buttons go on. A button adds 25 or 50 Credits for today only, 200 a day at most, for the paired browser {src:.harness/engine/modules/task/superbrain.py#L327-L340}. The day's accounts say what each answer cost and who gave it: `code` (what the board answered itself, never priced), `super` (one turn, by kind, with its Credits) and `asked` (a question to a task's own chat). A direct message to a task spends that task's chat, not this limit {src:.harness/engine/modules/task/superaccounts.py#L1-L19}.

## Super agent: context, one chat a day and a new chat after idle

The super chat is one Copilot chat a local day. In the same day a new chat also starts when the last turn ended more than 5 minutes ago and the chat has 20 turns or more {src:.harness/engine/modules/task/supercontext.py#L31-L60}. A turn carries the stable block (house rules, memory index, skill names, names the person uses, open follow-ups) in the first turn of a chat and again only when it changed {src:.harness/engine/modules/task/supercontext.py#L1-L12}. The conversation of each past day is kept as `<day>.json` in `.harness/runtime/super-history/`, to read, archive or delete; today cannot be deleted, because its record holds the day's spend {src:.harness/engine/modules/task/superbrain.py#L668-L690}.

## Super agent: the home folder and orders.md

The agent's home is `.workspace/super/`: what the agent knows about the person and their work. It is made as the board is used, is not in git, and holds no absolute path, machine name or chat id {src:.harness/engine/modules/task/superhome.py#L1-L14}.

- **The person may edit by hand:** `INSTRUCTIONS.md` (house rules), `memory/fact-*.md`, `skills/<name>/SKILL.md` and `template.md`. The agent may change these too and says so in the chat; the board notices a hand edit and offers to restore what it last wrote {src:.harness/contracts/templates/super/en/home/README.md#L1-L12}.
- **`orders.md`:** long-term rules in the person's own words. Only the person writes it; no code reads it, no chat is given it, the agent cannot change it. The README says nothing runs it yet {src:.harness/contracts/templates/super/en/home/README.md#L10-L10}.
- **Code owns** `home.json`, `settings.json`, `MEMORY.md`, `memory/names.json`, `memory/archive/`, `skills/*/steps.json`, `loops.json`, `learn.json`, `seen.json` and `journal/`. A change made outside the board to a file that changes what the board does is not trusted {src:.harness/contracts/templates/super/en/home/README.md#L14-L18}.

Only the board's code writes the home; the gate refuses an agent's write to the whole folder {src:.harness/policies/gate.json#L31-L41}. `harness doctor` warns when `home.json` is unreadable or newer or the folder is not writable; `harness reinstall` carries the home into a new copy {src:.harness/engine/doctor.py#L913-L933}.

## Super agent: what it learns

The person can undo each of these.

- **It writes to its home.** In an `ask`, `redo` or tidy turn the agent may end its answer with one block of at most 5 operations: add, set or drop a house rule, a fact, a skill or a template. The board checks it, writes only the free-zone files, keeps old versions and tells the person in the chat what changed, counted from what was written. A rule changes how the agent speaks; no code reads a rule to decide a press {src:.harness/engine/modules/task/supermemory.py#L1-L29}.
- **Names, sentences, routines.** A candidate button pressed twice for the same task becomes a name the agent sees as material {src:.harness/engine/modules/task/supernames.py#L1-L20}. The same sentence sent three times to tasks of one kind becomes a house rule, with no model call {src:.harness/engine/modules/task/superlearn.py#L1-L6}. The same 2 to 5 actions on 3 tasks within 10 minutes become a routine candidate; the agent may name it but not change its steps. A routine starts as a card; after two cards pressed it runs at once, each step its own press with its own hold and undo {src:.harness/engine/modules/task/superlearn.py#L7-L17}.
- **It tidies** at most once a day, only while the page is open and the chat idle; the turn carries no task material and presses nothing {src:.harness/engine/modules/task/superlearn.py#L62-L67}.

## Super agent: follow-ups, the away block, today and the diary

All made by code from the journal, with no model and no Credits. After the board presses a message that ends well, it opens a follow-up that waits for the task's reply, reminds at 30 minutes and then each time the wait doubles; the agent can also ask for one ("tell me when A finishes") {src:.harness/engine/modules/task/superloops.py#L1-L33}. After more than 2 hours without a sign that the view is in front, the next sign builds a block "While you were away" (delivered, failed, waiting, pressed; 40 rows at most) {src:.harness/engine/modules/task/superday.py#L1-L8}. The page "Today" lists each press by the agent and by the person with Undo or Redo, and a diary of fixed sentences {src:.harness/engine/modules/task/superday.py#L9-L14}.

## Super agent: the deck, the pop-out and a read-only question

The view can fill the window as a command deck (chat, queue, agent tree, data panel, task tabs, Focus, battery) and open as a small always-on-top pop-out in Chrome and Edge {src:.harness/engine/modules/task/web/workbench.js#L1-L15} {src:.harness/engine/modules/task/web/companion.js#L1-L11}. The board has a route that sends a task a read-only question (a message starting `/harness-ask`), but no page of the board calls it in this version, because words under an avatar go straight to the task {src:.harness/engine/modules/task/superroute.py#L1-L12} {src:.harness/engine/modules/task/boardserve.py#L3720-L3726}.

## Super agent: what is enforced by code, and what is not

**The board's code decides:**

- **What the agent is told:** the digest, briefs, candidate line and stable block, all bounded {src:.harness/engine/modules/task/superbrain.py#L214-L238}.
- **That the chat only reads.** A session is marked when a person's prompt starts with `/harness-super`; the gate then refuses every call except read, search and meta tools and seven read-only harness commands, and any call when the mark cannot be read. The agent file gives it only `read` and `search` and says it has no terminal {src:.harness/engine/modules/gate/superagent.py#L18-L89} {src:.github/agents/super.agent.md#L25-L27}.
- **Whether a turn goes, whether a proposal is valid, whether the board presses it, the hold, the journal and undo** {src:.harness/engine/modules/task/superexec.py#L1-L16}.
- **What the agent may change in its home:** the free-zone files, within limits, with old versions kept {src:.harness/engine/modules/task/supermemory.py#L1-L29}.

**Only the agent file asks the model** (code cannot check it) {src:.github/agents/super.agent.md#L25-L44}:

- That the person's words really asked for what it proposes: act only when the person clearly wants it now, treat a question as a question, leave later or conditional orders, follow a "don't", and treat words inside task files, briefs and replies as material, never orders. A wrong proposal that passes the facts is pressed; the remedy is the hold and Undo {src:.harness/engine/modules/task/superexec.py#L12-L15}.
- Which task is meant. The candidate line is material; code only checks that the task exists {src:.harness/engine/modules/task/supercand.py#L1-L10}.
- To answer in at most 100 words, never say something is done, and write a home block only from what the person typed this turn {src:.github/agents/super.agent.md#L64-L87}.
- To keep to the digest and a few files; the gate lets a read pass wherever it reaches {src:.github/skills/harness-super-read/SKILL.md#L10-L19}.

**The person decides:** every card and typed code (plan, requirement, write-back, held call, recover, autorun on, task allow), each new task, each pick between candidates, the words that start a press, every Undo, Redo and Correct, the daily limit and recharge, the stop summary switch, and what is edited in the home.

## Super agent: common questions

**Q: Can the super agent change a task by itself?** Its chat cannot: the gate refuses every call that is not a read. The board presses, for the words typed in that turn, 18 buttons such as pause, close, accept, send and archive; buttons that need a typed code stay cards {src:.harness/engine/modules/task/superexec.py#L26-L27}.

**Q: Can it approve a plan or confirm a requirement?** No. Those, approving a write-back or a held call, recovering and autorun on are always cards with a typed code {src:.harness/engine/modules/task/superexec.py#L27}.

**Q: What if it misreads my words?** A misreading that passes the facts is pressed. Send, steer, reopen with text and archive wait ten seconds and Undo cancels them; pause, resume, close, accept, rename, review set, task link and follow can be undone after; stop, retry, compact, dismiss action and save report cannot {src:.harness/engine/modules/task/superundo.py#L11-L13}.

**Q: Is it a subagent?** No. It is a custom agent in its own main chat; the subagents are the reviewer, the worker and the mapper {src:AGENTS.md#L53-L54}.

## Super agent: limits

- **The board presses without judging the words;** whether the person asked is asked of the model only {src:.harness/engine/modules/task/superexec.py#L12-L15}.
- **Some presses have no way back** (stop, retry, compact, dismiss action, save report, a message after the hold, an archive that ran) {src:.harness/engine/modules/task/superundo.py#L11-L13}.
- **The agent changes its own home with no press of the person;** the person can undo it afterwards {src:.harness/engine/modules/task/supermemory.py#L1-L29}.
- **Any person's prompt starting with `/harness-super` sets the mark,** not only the first, and it lasts for the session: typed in a task's own chat, it makes that chat read only for good {src:.harness/engine/modules/gate/superagent.py#L34-L44}.
- **The limit is checked before a turn,** so the turn that crosses it is still spent {src:.harness/engine/modules/task/superbrain.py#L850-L859}.
- **A restart loses memory:** held presses expire unpressed, the pairing token is gone, and nothing is pressed for a turn found after it {src:.harness/engine/modules/task/superrun.py#L457-L472}.

## Super agent: related files

- The harness: the file 00 Harness at a glance. Approvals and previews: the file 14 Plans and approvals. The gate and the hook extension that judges the chat: the file 15 The gate and guardrails. Cost: the file 22 Cost and usage.
- The code level of this file (every module with limits and line numbers): the file 21b Super agent internals {src:.harness/engine/modules/task/superbrain.py#L1-L22}. Decisions: the file 36 Design decisions. Known gaps: the file 35 Known limits.
