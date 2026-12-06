---
title: Requirement and intake
subject: Requirement and intake
layer: concept
file: 13 Requirement and intake
harness_tag: 731539ee
---
## Requirement and intake: what they are and what problem they solve

The requirement of a task is `REQ.md`, a page at the root of the task folder that the agent writes from what the person says and the documents they give, and that the person confirms. It has a "User confirmed" line and six sections: What to do; What not to do; Done when, as numbered items (`T1` shown by the task files, `R1` by a run the person does before the write-back, `A1` checked after deployment); Source; Not clear yet; Changes {src:.harness/contracts/templates/task/en/REQ.md#L1-L42}. Intake is how the person's documents get in: Word and Excel files are turned into Markdown and CSV by a program, with no AI, in the task's `REQ/` folder, which the agent reads and its edit tools cannot write {src:.harness/engine/modules/task/intake.py#L1-L11}. The problem solved: a request leaves things out, reads more than one way and changes over turns, so the plan, the work and the independent check go by one page the person has read, not by the chat {src:docs/05-design.md#L101-L109}.

## Requirement and intake: how the agent writes it, and the questions it asks

Writing `REQ.md` and asking are the agent's work, told by text; no code writes the requirement or judges what it says.

1. **Before the task**, the skill `harness-my-task` asks once, as numbered options: a new task or one to go on with; the kind; for `qa`, `rca`, `design` and `other`, whether a target repository changes or a script from the task runs on a server (then the tier is `full`). A look at a server or a small ticket chore is a `qa` task with no requirement. A task made on the board is opened first: the agent runs `task new` before it reads or asks, and its questions come inside the task {src:.github/skills/harness-my-task/SKILL.md#L20-L57}.
2. **Writing it.** From the `medium` tier on, `task new` makes `REQ.md` from the template and tells the agent to read `REQ/` and `REF/`, write the requirement as it understands it and ask the person to look {src:.harness/engine/core/messages.en.json#L14-L15}. What the person meant, nothing of the agent's own; what is unclear goes into "Not clear yet"; for kind `other`, "Done when" is asked first {src:.github/skills/harness-my-task/SKILL.md#L81-L112}.
3. **Asking until clear.** `generic-grill-me` looks facts up first and asks at most five questions a round, each with options and one recommended {src:.github/skills/generic-grill-me/SKILL.md#L24-L36}. With documents in `REQ/`, `generic-req-review` gives every item its source (file, section or sheet), checks the requirement against the knowledge base, and asks the five most blocking questions, numbered, only where documents contradict each other, are wrong, or do not match the knowledge base or the code {src:.github/skills/generic-req-review/SKILL.md#L24-L31}.
4. **Not finished.** While a line is still the template's `<...>`, the next-step text names the sections to finish {src:.harness/engine/modules/task/task.py#L322-L326}, and the page shows "Requirement not finished" and no Confirm button {src:.harness/engine/modules/task/taskdesk.py#L685-L695}.
5. **A plan waits for a clear requirement.** For a `full` task (`dev`, `test`, `kb`) the gate refuses the edit tools on `PLAN.md` while `REQ.md` is missing, still holds a line of template text, or lists a question under "Not clear yet"; a line that says "none" is no question. It lets the plan through once the person has confirmed the requirement as it is now. The agent is told the same in text: write `PLAN.md` in the same turn as `REQ.md` only when nothing is open, otherwise stop and ask {src:.harness/engine/core/tasks.py#L169-L198} {src:.harness/engine/modules/gate/handler.py#L85-L88} {src:.github/skills/harness-my-task/SKILL.md#L115}. A `light` or `medium` task has no such refusal.

## Requirement and intake: where documents go, and what Intake does with them

The person gives documents on the **Intake** tab of the task page or with `harness task intake` in a terminal; both run the same code {src:.harness/engine/modules/task/commands.py#L336-L354}. The tab shows for an open task that has a `REQ.md` (tiers `medium` and `full`) {src:.harness/engine/modules/task/taskdesk.py#L656-L663}. Every action of the tab that writes a file needs the paired browser; reading a file does not {src:.harness/engine/modules/task/boardserve.py#L3856-L3860}.

- **convert**: the original is kept untouched in `REQ/originals/`, its text is written beside it, and `<name>.convert.md` reports what was left out {src:.harness/engine/modules/task/intake.py#L278-L332}. A `.docx` becomes Markdown (headings, lists with Word's numbers as text, tables, footnotes, pictures in `REQ/media/`, tracked insertions, comments in a file of their own; headers, footers and contents dropped). An `.xlsx` becomes a CSV per sheet (hidden sheets, rows and columns skipped unless asked, merged cells repeated, formulas as last saved, colours not kept) {src:.harness/engine/modules/task/intakeconvert.py#L1-L15}.
- **No AI**: a `.docx` or `.xlsx` is zipped XML read with Python's standard library. `.xls` and PDF need `xlrd` or `pypdf`, installed by the person; the harness never runs an install {src:.harness/policies/tools.json#L8-L11}.
- Text and pictures are kept as they are; `.doc`, `.pptx` and unknown types only as originals with a note; a file over 28 MB is refused by the Intake tab before it is sent {src:.harness/engine/modules/task/web/desk.js#L2470-L2474}, and over 60 MB by the code that every path shares {src:.harness/engine/modules/task/intake.py#L285-L286}.
- **paste** saves a copied table or text, the way out for a file too odd to convert; **init** makes `REQ/INTAKE.md`, a short goal for the agent with "Human adds" for the person's lines and the knowledge base domain to scan {src:.harness/contracts/templates/task/en/INTAKE.md#L1-L15}.
- On the tab the person trims a file (a CSV opens as a table), puts it back as converted, deletes, and copies a ready message that tells the agent to read `INTAKE.md` and the converted files and write `REQ.md` {src:.harness/engine/modules/task/web/desk.js#L2749}. The text before conversion is kept in `REQ/.pristine/`, so that an edit can be undone {src:.harness/engine/modules/task/intake.py#L1-L11}.

`REF/` holds reference material (files added on the Files tab, an earlier task's conclusions copied by `task fork`, a hand edit kept by `task recover`); it is never written back {src:.harness/engine/modules/task/taskfork.py#L1-L10}. `INBOX/` holds results the person gives on the page (the file 11 Task). How the agent reads these is text: `INTAKE.md` first, the converted files, never the originals {src:.github/instructions/workspace.instructions.md#L34}. Code holds only this: for the chat that holds the task, the gate refuses the edit tools in `REQ/`, `REF/` and `INBOX/` {src:.harness/engine/modules/gate/handler.py#L94-L96} {src:.harness/engine/core/tasks.py#L40}.

## Requirement and intake: how the person confirms the requirement

The person presses **Confirm requirement** on the task page or runs `harness task confirm-req` in their own terminal; the gate refuses it on the agent's command line {src:.harness/policies/gate.json#L146-L152}. The code to type comes from a sha256 of the whole `REQ.md`; the file is read again under the task's lock, a change meanwhile is refused, and the harness writes "confirmed" and the date into the line and keeps a digest in `.task/task.json` {src:.harness/engine/modules/task/task.py#L601-L643}. The digest covers only the text directly under the headings What to do, What not to do and Done when, so an answered question, a source or a line in Changes undoes nothing. The digest stops at every heading of any level, and the template puts the numbered Done when items under three `###` sub-headings, so a change to those items does not change the digest and undoes neither the confirmation nor the plan's approval {src:.harness/engine/core/tasks.py#L213-L228} {src:.harness/contracts/templates/task/en/REQ.md#L16-L31}.

The requirement is confirmed first and the plan approved second, each with its own code. `task approve-plan` is refused while `REQ.md` still holds the template's text under What to do (message `plan.req.unwritten`) or is not confirmed as it is now (message `plan.req.unconfirmed`, which tells the person to press **Confirm requirement** and then approve the plan) {src:.harness/engine/modules/task/task.py#L500-L505}. When a plan is written on a requirement that is not confirmed, the agent's next-step text tells the user to press **Confirm requirement** first and then **Approve plan**, and not to run a command {src:.harness/engine/modules/task/task.py#L354-L357}, and the board shows the wait "the requirement waits for your confirmation" (wait reason `req`) {src:.harness/engine/modules/task/tasklife.py#L289-L294}. The plan's code: the file 14 Plans and approvals.

When a closed task that was written back is opened again, it starts a new round: the harness sets the confirmation line back to "not yet (round N: ...)" and forgets what was confirmed, so the requirement is confirmed again {src:.harness/engine/modules/task/task.py#L282-L313}.

What is only text: the code reads the confirmation line, not who wrote it, and the agent's edit tools may write `REQ.md` {src:.harness/engine/modules/task/taskreview.py#L90-L118}. A line the agent filled counts as confirmed only while no confirmation by the person is on record; after one, a change to the three sections counts as changed whatever the line says. At any time, deleting the line or `REQ.md` makes the state "none": nothing to confirm, and `approve-plan` approves the plan alone, with the person's code over `PLAN.md` only {src:.harness/engine/modules/task/task.py#L582-L598}. The agent is told never to touch the line {src:AGENTS.md#L51}.

## Requirement and intake: what happens when it changes after the plan was approved

The plan's approval keeps the digest of the requirement it was approved for, so a change to What to do, What not to do or the text directly under Done when undoes it {src:.harness/engine/core/tasks.py#L231-L243}. Then, for the chat that holds the task, the gate refuses the edit tools under `DEV/` {src:.harness/engine/modules/gate/handler.py#L89-L92}; the dry run and the write-back are refused {src:.harness/engine/modules/task/task.py#L999-L1003} {src:.harness/engine/modules/task/task.py#L1072-L1081}; autorun stops {src:.harness/engine/modules/task/autorun.py#L313-L314}; the stage falls back to the requirement {src:.harness/engine/modules/task/taskstages.py#L62-L67}. `task approve-plan` is refused until the person confirms the changed requirement again; then the person approves the plan again, with its own code {src:.harness/engine/modules/task/task.py#L500-L505}. The work in `DEV/` stays.

What is text: at every prompt of a task with a `REQ.md`, the hook tells the agent to change `REQ.md` first, with a line in Changes, when the person asks for something different {src:.harness/engine/core/messages.en.json#L125}. A change said in the chat and never written into `REQ.md` undoes nothing.

## Requirement and intake: linked tickets

A task may name tickets of an outside tool (`ado:300100`). The person gives them in the New task window, and the first message tells the agent to run `task link add` for each once the task is open {src:.harness/engine/modules/task/chatnew.py#L218-L219}; or the agent runs it for an id the person gave {src:.github/skills/harness-my-task/SKILL.md#L112}. The harness keeps only the type and id; it copies nothing of the ticket into `REQ/` or `REQ.md` {src:.harness/engine/modules/task/tasklife.py#L664-L692}. No task rule tells the agent to read a linked ticket for the requirement; when the person names it, the tool pack's reads run without asking, and what the agent takes from it goes into `REQ.md` to be confirmed like any source {src:.harness/toolpacks/ado/skills/ado-workitem/SKILL.md#L14-L30}. Writes to tickets: the file 19 Tool packs, connections and MCP.

## Requirement and intake: which tasks need a confirmed requirement

- **`light`** (`qa` by default): no `REQ.md`, no `REQ/`, no Intake tab {src:.harness/engine/modules/task/tasklife.py#L39-L45}.
- **`medium`** (`rca`, `design`, `other`): `REQ.md` and Intake are there and the page offers Confirm, but until a plan is written nothing waits for it, and the agent is told not to ask {src:.harness/engine/modules/task/taskdesk.py#L680-L682} {src:.github/skills/harness-my-task/SKILL.md#L108}. Once a `PLAN.md` is written and not approved, and the requirement is not confirmed, the board shows the same wait as for a `full` task (a `test` task is the exception: it writes nothing back) {src:.harness/engine/modules/task/tasklife.py#L289-L294}.
- **`full`** (`dev`, `test`, `kb`, or a task raised to full): the board shows "the requirement waits for your confirmation" from the start, until it is confirmed {src:.harness/engine/modules/task/tasklife.py#L316-L321}; and the gate refuses `PLAN.md` while the requirement is unclear (see above) {src:.harness/engine/modules/gate/handler.py#L85-L88}.

The hard check is `task approve-plan`, in any tier: when `REQ.md` has a confirmation line, no plan is approved on a requirement unwritten, unconfirmed or changed {src:.harness/engine/modules/task/task.py#L500-L505}.

## Requirement and intake: what is enforced by code, and what is only an instruction

By code: the person's folders are closed to the task chat's edit tools; documents are converted by a fixed program; `confirm-req` and `approve-plan` need a person and a code, and the gate refuses them to the agent; in a `full` task the edit tools are refused `PLAN.md` while the requirement has template text or open questions; a plan is refused on an unconfirmed or changed requirement when the line exists, and a change to the three sections undoes its approval {src:.harness/policies/gate.json#L146-L152} {src:.harness/engine/core/tasks.py#L186-L198} {src:.harness/engine/core/tasks.py#L231-L243}.

By instruction only: writing `REQ.md`, the questions, reading `INTAKE.md` and never the originals (nothing stops a read of `REQ/originals/`), changing `REQ.md` first, leaving the line alone {src:.github/skills/generic-req-review/SKILL.md#L24-L31} {src:.github/instructions/workspace.instructions.md#L34}. Only the person checks that `REQ.md` says what they meant, by reading it.

## Requirement and intake: why it is built this way, and what was tried before

**The agent writes, the person confirms.** A prompt leaves things out and the requirement changes over turns, so no single prompt is the requirement {src:docs/05-design.md#L101-L109}.

**The confirmation grew into a gate.** The harness fills the confirmation line, after a code the person types {src:.harness/engine/modules/task/task.py#L601-L606}. The plan is bound to three sections of the requirement, so a change to what is asked undoes the approval and a note in Changes does not {src:.harness/engine/core/tasks.py#L231-L243}. A plan is approved only on a requirement the person confirmed first {src:.harness/engine/modules/task/task.py#L488-L490}. The gate refuses to write the plan of a `full` task beside an open requirement, because that plan is thrown away when the answer changes it {src:.harness/engine/core/tasks.py#L186-L198}. Only `full` waits for the requirement from the start, because an analysis or a design goes from clues to result in one run {src:.harness/engine/modules/task/taskdesk.py#L680-L682}.

**Intake by a program.** A Word or Excel file is mostly layout; a model reading it spends tokens on that and may drop a part silently. So a program converts, keeps the original and says what it lost, and the person trims {src:docs/05-design.md#L227-L229}.

## Requirement and intake: common questions

**Q: Our requirements come as Word and Excel files. How does the agent get them, and is AI used to read them?** You drop them on the task's Intake tab: a program writes Markdown or CSV beside the original with a report of what it left out, and the agent reads those. No AI is used, so no tokens and no number changed {src:.harness/engine/modules/task/intakeconvert.py#L1-L15}.

**Q: How do I start a task and give the agent my requirement documents?** Say in one sentence what you want, drop the documents on Intake, and confirm the `REQ.md` the agent writes with **Confirm requirement**. On screen: the harness tutorial "1 A day with the harness".

**Q: Can the agent confirm its own requirement?** Not with the command: the gate refuses it, and it asks a person for a code. But the code reads a text line of `REQ.md`, which the agent can write {src:.harness/engine/modules/task/taskreview.py#L90-L118}.

**Q: What if I change my mind after approving the plan?** Once `REQ.md` says so in its three sections, the plan's approval lapses: the task chat's edit tools are refused in `DEV/` (a terminal command is not checked there) and the write-back is refused until you confirm the requirement again and then approve the plan again {src:.harness/engine/core/tasks.py#L231-L243}.

**Q: Does an RCA or design task need a confirmed requirement?** Not to start: only a `full` task waits for it from the start. But a plan on an unconfirmed requirement is never approved, in any tier {src:.harness/engine/modules/task/taskdesk.py#L680-L682} {src:.harness/engine/modules/task/task.py#L500-L505}.

## Requirement and intake: limits

- **The confirmation is a text line**: a line the agent filled counts only before the person's first confirmation; deleting the line or `REQ.md` at any time means nothing to confirm. The plan still needs the person's code {src:.harness/engine/modules/task/task.py#L582-L598}.
- **The person's folders are closed to the edit tools only.** `task intake` is not a person-only command, and the terminal checks do not cover `REQ/`, `REF/` or `INBOX/`, so a terminal copy or `harness task intake convert` run by the agent is not refused {src:.harness/engine/modules/gate/handler.py#L120-L153} {src:.harness/engine/modules/task/commands.py#L336-L354}.
- **The converter copies, it does not understand**: it cannot tell the important sheet, drops colours, and a number only in a picture is not read reliably {src:.harness/engine/modules/task/intakeconvert.py#L1-L15}.
- **A `medium` task does not wait for its requirement until it has a plan**: with no plan, a changed `REQ.md` stops nothing; with a `PLAN.md`, `approve-plan` refuses and the board shows the wait, as for any tier {src:.harness/engine/modules/task/tasklife.py#L289-L294}.

## Requirement and intake: related files

The task, its tiers and folders: 11 Task. Approval codes: 14 Plans and approvals. The gate: 15 The gate and guardrails. Checks against `REQ.md`: 17 Independent checks. The knowledge base: 18 Knowledge base. Tickets and connections: 19 Tool packs, connections and MCP. The code-level detail (the digest, `req_state`, the steps of `confirm-req` and `approve-plan`, the converter and its report, the "Done when" items and `RUNS/`): 13b Requirement and intake internals. To do it step by step, see the harness tutorial "1 A day with the harness" in `3 Courses/Harness tutorials/` {src:.harness/engine/modules/task/intake.py#L1-L11}.
