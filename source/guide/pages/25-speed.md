---
title: Speed
subject: Speed
layer: concept
file: 25 Speed
harness_tag: 731539ee
---
## Speed: what it is and what problem it solves

Speed is how fast the harness answers while agents work, and how little the board costs the computer while it watches them. The first part is the hook: before every tool call Copilot waits for the harness to judge it, so that time is added to every step an agent takes {src:.harness/engine/hookdeadline.py#L1-L4}. The second is the board: before 1.9 an open page made it read the files of every task every 3 seconds, which competed with the hooks on a computer where each file read is slow {src:docs/06-cost-optimization.md#L303-L309}. The answer to both is to do the work once, in a process that stays, and only when something changed.

Since 1.9, a hook call starts no Python process while the board's judging service answers it; when the service gives no signed answer (the board is closed, or its answer is late, wrong or unsigned), the extension starts `launch.py` for that call {src:.github/extensions/harness/hooks.mjs#L258-L286}. A Copilot extension in `.github/extensions/harness/` receives every hook event of a chat in one long-lived process and asks the judging service inside the board over `127.0.0.1` {src:.github/extensions/harness/hooks.mjs#L1-L9} {src:.harness/engine/modules/task/hookserve.py#L1-L10}. The command `harness speed` shows where the time of the agents goes {src:.harness/engine/core/speed.py#L1-L14}.

## Speed: how one hook call travels

![One hook call: Copilot sends an event to the extension, the extension asks the board's judging service, which judges and signs the answer; with no signed answer the extension starts launch.py, and when nothing can judge a tool call is refused](fig/hook-path.svg)

1. **Copilot sends the event** to the extension, which registers nine hooks (session start, prompt, prompt transformed, before and after a tool call, after a failed call, subagent start and stop, agent stop) {src:.github/extensions/harness/hooks.mjs#L26-L36}.
2. **The extension translates it** into the payload the engine knows, and renames Copilot's tool names (`bash`, `view`, `edit`) to the engine's {src:.github/extensions/harness/hooks.mjs#L67-L111}.
3. **It asks the board.** It reads the port and key from `.harness/runtime/hookserve.json`, connects, and sends a signed request only after the service has proved it holds the key {src:.github/extensions/harness/hooks.mjs#L163-L257}.
4. **The board judges.** The service answers `queued`, then `start`, then the signed answer. The judgment is `hook.answer`, the function a hook process runs, so there is one judgment and it is not copied {src:.harness/engine/modules/task/hookserve.py#L499-L578} {src:.harness/engine/hook.py#L590-L598}. What the gate decides is in the file 15 The gate and guardrails.
5. **The extension answers Copilot.** An unsigned answer is never a pass; a deny stays a deny; a pass signed as from a board chat becomes `allow`, and in any other chat an empty answer is left to Copilot {src:.github/extensions/harness/hooks.mjs#L306-L318}.

## Speed: what happens when the board is closed, slow or busy

When the service gives no signed answer, the extension starts one `python -S .harness/engine/launch.py` for that call. `launch.py` asks the service once more and then loads the engine and judges in its own process, as every hook did before the service existed {src:.github/extensions/harness/hooks.mjs#L260-L301} {src:.harness/engine/launch.py#L64-L75}. The cases:

- **Board closed:** the service removes `hookserve.json` when it stops, so the extension starts `launch.py` at once {src:.harness/engine/modules/task/hookserve.py#L278-L306} {src:.github/extensions/harness/hooks.mjs#L163-L172}. The guard that stops a turn nobody judges runs in the board (file 15 The gate and guardrails), so with the board closed nothing stops such a turn {src:.harness/engine/modules/task/judgeguard.py#L1-L10}.
- **Service refuses:** when the request is unsigned, too late, or the engine files on disk are not the ones it loaded, or the temp folder or Python differ {src:.harness/engine/modules/task/hookserve.py#L12-L15}.
- **Service busy:** the calls of one session are judged one at a time, different sessions side by side, and a tool call judged on a copy of the session state waits for no one {src:.harness/engine/modules/task/hookserve.py#L17-L21} {src:.harness/engine/hook.py#L183-L196}. The extension waits at most 180 seconds for its turn {src:.github/extensions/harness/hooks.mjs#L17-L23}.
- **Nothing can judge:** with under 3 seconds left, or when `launch.py` gives no answer, a tool call is refused with words that say it could not be judged and should be run again; every other event gets no answer {src:.github/extensions/harness/hooks.mjs#L294-L331}.

A slow fallback costs time, never a weaker check: the same engine runs, and the record of each call says who judged it (`via`) and why (`why`) {src:.harness/engine/hook.py#L639-L640}. For a chat the board started, the board stops a turn once a tool call has come, more than 30 seconds have passed since the turn began and the extension is not connected {src:.harness/engine/modules/task/judgeguard.py#L19} {src:.harness/engine/modules/task/judgeguard.py#L149-L161}; that rule belongs to the file 15 The gate and guardrails.

## Speed: the time limits, and why hooks were slow before

Copilot waits 600 seconds for a hook and then runs the call without the harness, so the harness answers 60 seconds earlier, at second 540, with a refusal that says the computer is busy and the call should be run again; the extension counts the same 540 seconds from the moment it takes the call {src:.harness/engine/hookdeadline.py#L1-L21} {src:.github/extensions/harness/hooks.mjs#L18-L19}. A comment says no setting and no environment variable changes these numbers, because an agent could set one {src:.harness/engine/hookdeadline.py#L15}. Inside one judgment a lock is waited for 120 seconds; a page or a command waits 20 {src:.harness/engine/core/state.py#L34-L43}.

Before the service, every hook call was a new Python process that loaded the whole engine: 4 to 8 seconds on a work computer where security software reads every file {src:.harness/engine/hookclient.py#L1-L5}. The release notes of 1.8.58 give the first measurement of the judging service, taken on the maintainer's Mac, which is not slowed: a hook went from about 0.45 to 0.15 seconds, and seven edits sent together from 0.8 to 0.3 seconds {src:docs/07-release-notes.md#L33}. The commit message of 1.8.58 (7baa81bb) records a median hook of 4 to 8 seconds and 267 seconds for a batch of ten edits sent together. In the harness's lab (a Mac slowed to behave like an office machine, a replay of 10 agents, 222 hook calls) the median `PreToolUse` hook took 33.1 seconds with 1.8 and 8.1 with 1.9, and three calls that timed out and ran unjudged became none {src:docs/06-cost-optimization.md#L322-L337}. The lab numbers and the Mac numbers are not work-computer measurements.

## Speed: how to measure it with harness speed

`harness speed [--days N]` reports, by fixed rules and with no model, where the time goes and what is slow now {src:.harness/engine/cli.py#L195-L197}. Parts, each independent {src:.harness/engine/core/speed.py#L1-L14}:

- **History:** from Copilot's own records of the last 7 days (up to 90), the middle time of a model call, first word, hook and tool call, grouped by how many agents were busy (1, 2-3, 4 or more), with the share of each {src:.harness/engine/core/speedhist.py#L1-L20}.
- **Hook start, now, network, VS Code:** Copilot's hook time minus the log's time for the hook's own code; the time to start a Python and a shell process, CPU, memory and the busiest processes; DNS, proxy, `CONNECT` and TLS to the Copilot server (a handshake only, no request); the seconds a VS Code start took {src:.harness/engine/core/speedhost.py#L1-L14} {src:.harness/engine/core/speednet.py#L1-L13}.
- **Board:** while the board of this folder runs, the requests, CPU time and file-cache checks of the last minute and the eight busiest names; no task name is in it {src:.harness/engine/core/speed.py#L50-L76}. It comes from the board's meter, which is off unless the board server turns it on {src:.harness/engine/core/meter.py#L1-L6}.

A one-line verdict names the biggest share among model, tool and hook (a group needs 20 calls), with notes for CPU at 85 percent or more, under 10 percent memory free, a Python start over 1 second, or a failed network step {src:.harness/engine/core/speed.py#L114-L196}. Each run is kept (the newest 30) and the run before is shown next to it, so run it once when quiet and once while several agents work {src:.harness/engine/core/speed.py#L201-L239}. It keeps numbers and process names only; nothing leaves the computer.

## Speed: how the board does less work

- **Each file once per drawing.** With 23 tasks and nothing changed, one drawing of the task list made 1,140 file checks before and 488 now; a file read before is opened again only when its time, size, inode or change time differ {src:.harness/engine/core/filecache.py#L1-L18} {src:docs/07-release-notes.md#L31}. The same idea first came in 1.8.25, which measured a task page at about 30 files read instead of about 360 {src:docs/07-release-notes.md#L134}.
- **No task lock every 3 seconds:** the chat binding is compared with no lock, and the lock is taken only to write {src:.harness/engine/modules/task/chatlink.py#L105-L127}.
- **Told, not asked.** Only rows of tasks marked as changed are rebuilt; a rebuild of every task is a safety net every 15 minutes, less often while it finds nothing, and the timers run only while a page is open and in front {src:.harness/engine/modules/task/statehub.py#L1-L27} {src:.harness/engine/modules/task/statehub.py#L47}. The judging service tells the board which session it judged.
- **Commands load less:** `task status` loads about 200 modules instead of 350, and no board server {src:.harness/engine/core/lazywork.py#L1-L7} {src:docs/07-release-notes.md#L32}.
- **Less background work:** the readiness check for a page that does not watch the checks runs at most every 15 minutes, and `gh`'s signed-in answer is kept 5 minutes {src:.harness/engine/modules/task/ready.py#L53-L56}. The models are read every 15 seconds only while a page that shows them is open, else every 2 minutes, so a Copilot sign-out can show 2 minutes late on the task list {src:.harness/engine/modules/task/vslink.py#L43-L45}.

These memories serve only the board: a hook, the gate and a command read the files every time {src:docs/06-cost-optimization.md#L318}.

## Speed: slow computers

A fixed time limit makes slowness look like a failure: red lines, buttons off, a second board started. The board measures how slow the computer is (the time to start `python -c pass`, divided by 0.3 seconds) and multiplies every limit that is not a guardrail by a factor from 1 to 5; `board.slow_factor` sets it by hand, up to 10 {src:.harness/engine/core/pace.py#L1-L9} {src:docs/07-release-notes.md#L135}. The guardrails keep their limits: the hook timeout, the state lock and the approval waits do not use it, so a slow computer makes a decision late, never different {src:.harness/engine/core/pace.py#L7}. Also: the Enter screen's answer is worked out on a thread of its own, and a person's actions on the board go to VS Code on a lane of their own {src:.harness/engine/modules/task/ready.py#L59} {src:.harness/engine/modules/task/vslink.py#L63-L66} {src:docs/07-release-notes.md#L147-L148}.

## Speed: how it differs from Cost and usage

Cost and usage (the file 22 Cost and usage) is about Copilot Credits. The harness's hooks, gate and commands call no model and spend none, so a faster hook saves waiting time, not Credits {src:docs/06-cost-optimization.md#L5-L13}. Speed is also not the gate: the gate decides whether a call is allowed; Speed is how the question reaches it and how long that takes (see the file 15 The gate and guardrails).

## Speed: what is enforced by code, and what is not

- **Code:** the signatures; an unsigned answer is never a pass; the deadline at 540 seconds; the fallback to `launch.py`; the service refusing when it is not sure it would judge as a hook process would; the speed memories existing only in the board; the guardrails outside the slow factor {src:.github/extensions/harness/hooks.mjs#L306-L318} {src:.harness/engine/hookdeadline.py#L15} {src:.harness/engine/core/pace.py#L7}.
- **Test:** every hook call of the existing hook tests is judged by both the service and a hook process and the outputs and files compared {src:.harness/tests/test_hookequiv.py#L1-L16}.
- **Text:** the refusal at the deadline asks the agent to run the call again and tell the user if it keeps happening; nothing enforces that {src:.harness/engine/hookdeadline.py#L20-L21}.
- **A person:** reading the verdict, setting `board.slow_factor`, closing finished tasks, since the board's cost at rest grows with open tasks {src:docs/06-cost-optimization.md#L376-L378}.

## Speed: common questions

**Q: Why was the agent slow before 1.9?** Each hook call loaded the engine in a new process (4 to 8 seconds on a work computer), and the board re-read every task's files every 3 seconds {src:.harness/engine/hookclient.py#L1-L5} {src:docs/06-cost-optimization.md#L305-L309}.

**Q: Does a faster hook mean weaker checks?** No. The service runs the same `hook.answer` and leaves the call to a hook process whenever it is not sure of the same answer; the gate reads files for every call. One condition is new: a call is judged only while the extension is loaded, which the board checks before it sends (see the file 15) {src:.harness/engine/hook.py#L590-L598} {src:.harness/engine/modules/task/hookserve.py#L12-L15} {src:docs/05-design.md#L169}.

**Q: What happens if the board is closed?** The extension starts `launch.py` for each call: the same decision, with the 4 to 8 seconds back {src:.github/extensions/harness/hooks.mjs#L163-L172} {src:.harness/engine/launch.py#L64-L75}.

**Q: What if the computer is overloaded?** The call waits up to 180 seconds for the board, then `launch.py` judges it; at second 540 a call still not judged is refused with words to run it again, which is better than running ungated at 600 {src:.github/extensions/harness/hooks.mjs#L17-L23} {src:.harness/engine/hookdeadline.py#L1-L4}.

**Q: Can I change the hook limits?** Not the 600, 540 and 60 seconds. You can set `board.slow_factor`, `speed.host`, `speed.days`, and `board.hook_service` to false, after which the board runs no judging service and sends nothing to its chats {src:.harness/engine/hookdeadline.py#L15} {src:.harness/engine/modules/task/policy.py#L54-L57} {src:.harness/engine/modules/task/vslink.py#L1511-L1518}.

## Speed: limits

- **The docs/06 numbers are lab numbers** from a slowed Mac copy; on an office machine the board's file work weighs less and process starts weigh more {src:docs/06-cost-optimization.md#L374}.
- **With no board, hooks are as slow as before** {src:.harness/engine/hookclient.py#L1-L5}.
- **A change nobody tells the board of shows late:** a hand edit of a file other than the five task files shows when you return to the page or at the next scan, 15 minutes or more {src:docs/06-cost-optimization.md#L342-L353}.
- **A busy board stays busy:** with 10 tasks running, a change takes 2 to 3 seconds to reach the list, 9 at worst {src:docs/06-cost-optimization.md#L379}.
- **`harness speed` knows only Copilot's records on this computer** (the newest 200 files) and its hook-start line still reads as the cost of starting a process, though with the extension no process starts {src:.harness/engine/core/speedhist.py#L13} {src:.harness/engine/core/messages.en.json#L5494}.

## Speed: related files

The file 25b Speed internals (constants, protocol, order of waits, what fails). Also 15 The gate and guardrails, 12 The board, 22 Cost and usage, 24 Setup, doctor and upgrade, 31 How it is built and 34b Why each version changed {src:.harness/engine/hookdeadline.py#L1-L4}.
