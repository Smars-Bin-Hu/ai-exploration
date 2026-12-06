---
title: Code map
subject: Code map
layer: reference
file: 32 Code map
harness_tag: 1.9.8
---

## Code map: what this file holds

The code map lists the harness at version 1.9.8 one module at a time, not one file at a time: the entry points and the hook extension, the engine core, the gate, the task module (in its parts), the observe and evalcheck modules, the policies, the contracts, the agents, the skills and the text rules. Each entry names the module, says in a sentence what it does (taken from the module docstring of its main file, or from the `description` of a policy or a skill) and gives the code location of that sentence; the files that belong to the module are named after it, with no location of their own. The engine has 277 Python and data files under `.harness/engine/` (not counting the board's pages), grouped here into 37 entries. It answers "where in the code is X" and "which module does Y". The engine's own index of its parts is `.harness/INDEX.md` {src:.harness/INDEX.md#L132}.

## Code map: entry points and the hook extension

- **The hook entry and how it is started**: The only judgment of a hook call. One process per hook event (`main`), or the board's judging service for a hook process that asked it (`answer`, called by `modules/task/hookserve.py`). {src:.harness/engine/hook.py#L2-L16} Files (4): `hook.py`, `hookclient.py`, `hookdeadline.py`, `launch.py`.
- **The command line**: Command line entry for agents and people: \<python\> .harness/engine/cli.py \<command\> (python on Windows, python3 elsewhere). {src:.harness/engine/cli.py#L2-L21} Files (1): `cli.py`.
- **Doctor**: `cli.py doctor`: check that registry, files, hook config, and policies agree. {src:.harness/engine/doctor.py#L1} Files (1): `doctor.py`.
- **The integrity list of the guardrail files**: The integrity list of the guardrail files. Standard library only: the hook reads it before it imports any of the engine. {src:.harness/engine/integrity.py#L1-L10} Files (1): `integrity.py`.
- **Adapters (Copilot payloads in and out)**: Runtime adapters: raw hook payload \<-\> HookEvent / Decision. {src:.harness/engine/adapters/__init__.py#L1} Files (4): `__init__.py`, `common.py`, `copilot_vscode.py`, `tool_kinds.json`.
- **The module package**: Pluggable modules. Each one exposes handle(event, ctx) -\> Decision \| None and imports only core/. {src:.harness/engine/modules/__init__.py#L1} Files (1): `__init__.py`.
- **The Copilot extension** (`.github/extensions/harness/`): every hook call of a Copilot chat goes to it. `extension.mjs` is the wiring {src:.github/extensions/harness/extension.mjs#L1-L2}; `hooks.mjs` is the logic: it translates the input, asks the board's judging service and, when no signed answer comes, starts `launch.py` once {src:.github/extensions/harness/hooks.mjs#L1-L9}. It answers 9 events: `SessionStart` {src:.github/extensions/harness/hooks.mjs#L27}, `UserPromptSubmit` {src:.github/extensions/harness/hooks.mjs#L28}, `userPromptTransformed` {src:.github/extensions/harness/hooks.mjs#L29}, `PreToolUse` {src:.github/extensions/harness/hooks.mjs#L30}, `PostToolUse` {src:.github/extensions/harness/hooks.mjs#L31}, `PostToolUseFailure` {src:.github/extensions/harness/hooks.mjs#L32}, `SubagentStart` {src:.github/extensions/harness/hooks.mjs#L33}, `SubagentStop` {src:.github/extensions/harness/hooks.mjs#L34}, `Stop` {src:.github/extensions/harness/hooks.mjs#L35}.
- **The module registry** (`.harness/registry.json`) says which module gets which event:
  - `task` (on): `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `SubagentStart`, `SubagentStop`, `Stop`; 250 files and folders {src:.harness/registry.json#L117-L368}.
  - `gate` (on): `PreToolUse`, `UserPromptSubmit`, `SessionStart`, `PostToolUse`, `PostToolUseFailure`; 51 files and folders {src:.harness/registry.json#L388-L440}.
  - `observe` (on): `PostToolUseFailure`; 3 files and folders {src:.harness/registry.json#L455-L459}.
  - `evalcheck` (on): no hook event (command line only); 3 files and folders {src:.harness/registry.json#L472-L476}.
- **The `harness` command and the start files**: `.harness/bin/harness`: Short command for people and agents (macOS/Linux): harness \<command\> ... {src:.harness/bin/harness#L2-L5}; `.harness/bin/harness.cmd`: Short command for people and agents (Windows): harness \<command\> ... {src:.harness/bin/harness.cmd#L2-L5}; `Start Harness.command`: Double-click on macOS: starts the task board of this copy in the background, with a small start window; this Terminal window is hidden meanwhile and … {src:Start Harness.command#L2}; `Start Harness.cmd`: Double-click on Windows: starts the task board of this copy in the background. {src:Start Harness.cmd#L2}.

## Code map: engine core

The engine core is what every module imports; a module imports only `core/` and itself (`modules/__init__.py` says so). The core is grouped here by what its files are for.

- **Events, session state, policy and messages**: Engine core: config, session state, events, fail-open, logs. Modules only import from here. {src:.harness/engine/core/__init__.py#L1} Files (23): `__init__.py`, `clip.py`, `config.py`, `context.py`, `events.py`, `failopen.py`, `filecache.py`, `lazywork.py`, `messages.en.json`, `messages.py`, `messages.zh.json`, `miniyaml.py`, `once.py`, `output.py`, `paths.py`, `procenv.py`, `registry.py`, `render.py`, `repo_paths.py`, `schema.py`, `state.py`, `treewatch.py`, `user.py`.
- **Approvals, person checks and held calls**: A person's approval at a terminal: the one mechanism behind approve-plan, approve-promote and recover. {src:.harness/engine/core/approval.py#L1-L8} Files (12): `approval.py`, `approvals.py`, `askmark.py`, `boardperson.py`, `breaker.py`, `gitcard.py`, `inputfiles.py`, `outbox.py`, `personcmds.py`, `pinfiles.py`, `statements.py`, `termcard.py`.
- **Guardrail floor and shared reading**: The guardrail files every Level must protect. Core knows them so the gate and promote share one floor. {src:.harness/engine/core/guardrails.py#L1} Files (3): `gitread.py`, `govern.py`, `guardrails.py`.
- **Logs, call records and the eval record**: JSONL logs under .harness/runtime/logs/. Logging must never raise. {src:.harness/engine/core/logs.py#L1-L8} Files (8): `callrecord.py`, `calls.py`, `evalrecord.py`, `hookack.py`, `logs.py`, `postmatch.py`, `redact.py`, `unseen.py`.
- **Tasks, targets and watched jobs**: A task: where its files live and what its state says. Core knows it so the gate need not import the task module. {src:.harness/engine/core/tasks.py#L1-L8} Files (5): `autorunfiles.py`, `notify.py`, `targets.py`, `tasks.py`, `watches.py`.
- **Connections, outside systems and tool packs**: Connections and the person's identities for them. The harness knows no type of connection: a type is a file a tool pack brings. {src:.harness/engine/core/connections.py#L1-L17} Files (11): `connections.py`, `connlayers.py`, `launchenv.py`, `netonly.py`, `pinpython.py`, `procrun.py`, `programs.py`, `reach.py`, `readyitems.py`, `systems.py`, `toolpacks.py`.
- **Knowledge base and company content**: The knowledge base standard, v1: a fixed form, so that scripts can check it and find what went stale. {src:.harness/engine/core/kbstd.py#L1-L13} Files (14): `company.py`, `domainskills.py`, `kbatlas.py`, `kbaudit.py`, `kbdetail.py`, `kbextract.py`, `kbgraph.py`, `kblearn.py`, `kbmap.py`, `kbmigrate.py`, `kbreads.py`, `kbstatus.py`, `kbstd.py`, `standards.py`.
- **Copilot and the board's agent host**: The board's own agent host: VS Code's standalone agent host, started by the board, with no editor window. {src:.harness/engine/core/agenthost.py#L1-L15} Files (6): `agenthost.py`, `ahp.py`, `copilot_events.py`, `copilotacct.py`, `ghauth.py`, `oldhooks.py`.
- **Speed and pace**: `harness speed`: where the time of the Copilot agents goes on this computer, and what is slow now. {src:.harness/engine/core/speed.py#L1-L14} Files (6): `meter.py`, `pace.py`, `speed.py`, `speedhist.py`, `speedhost.py`, `speednet.py`.
- **Setup, skills and the first-run wizard**: Settings and the first-run wizard: what the page `/setup` and the Settings window read and write. {src:.harness/engine/core/setup.py#L1-L4} Files (8): `reinstall.py`, `setup.py`, `shortcmd.py`, `skillboard.py`, `skillcheck.py`, `skillgroups.py`, `starticon.py`, `wizard.py`.
- Data files: `messages.en.json` and `messages.zh.json` hold every sentence the hooks and the CLI say, in English and Chinese; `tool_kinds.json` of the adapters names the kinds of tool calls.

## Code map: gate module

- **The gate handler, its policy and its refusals**: Gate hook handler. PreToolUse only. It guards writes and never blocks a read. {src:.harness/engine/modules/gate/handler.py#L1-L14} Files (10): `__init__.py`, `approvals.py`, `builtin.py`, `commands.py`, `failclosed.py`, `fallback.py`, `handler.py`, `outbox.py`, `policy.py`, `rules.py`.
- **Terminal commands and git**: Terminal commands: what writes a guardrail file, what is denied, what needs a person to confirm. {src:.harness/engine/modules/gate/terminal.py#L1-L6} Files (10): `buildtools.py`, `gitcard.py`, `gitcmd.py`, `harnesscmd.py`, `listrules.py`, `readings.py`, `scriptcheck.py`, `shellvars.py`, `shellwords.py`, `terminal.py`.
- **Secret files and a broken target file**: Who may read the secret files: `.harness/.env` (the person's identities), `.harness/runtime/hookserve.json` (the key of the hook service in the board) and, the board's approval records `.harness/runtime/action-approvals.json` and `git-approvals.json` (each … {src:.harness/engine/modules/gate/keyguard.py#L1-L27} Files (2): `keyguard.py`, `targetfault.py`.
- **Outside systems, waiting and watched jobs**: External actions: the protocol for a call that reaches a system outside this repository (a cloud, a database, a ticket system). {src:.harness/engine/modules/gate/external.py#L1-L24} Files (4): `external.py`, `jobwatch.py`, `pin.py`, `wait.py`.
- **Read-only chats**: A question to a task through the board. A message to a task's chat that starts with `/harness-ask` makes that one turn read-only. {src:.harness/engine/modules/gate/askturn.py#L1-L5} Files (2): `askturn.py`, `superagent.py`.

## Code map: task module: hook service and judge guard

- **The board's judging service for hook calls**: The board's judging service for hook calls. {src:.harness/engine/modules/task/hookserve.py#L1-L27} Files (1): `hookserve.py`.
- **The guard of the board's own chats**: What the board decides about its own chats when the Copilot extension that judges their tool calls may be missing. {src:.harness/engine/modules/task/judgeguard.py#L1-L7} Files (1): `judgeguard.py`.

## Code map: task module: autorun

- **Autorun: the run, its start, its relay and its spend limit**: Autorun (beta): the default agent only schedules; a worker does one TODO step at a time, and a fact says when the run stops. {src:.harness/engine/modules/task/autorun.py#L1-L25} Files (5): `autorun.py`, `autorun_board.py`, `autorun_relay.py`, `autorun_spend.py`, `autorun_start.py`.
- **Subagents, workers and the choice of a model**: The Subagents switches of a task and its one Credits limit (parallel-subagents goal, DESIGN section 7). {src:.harness/engine/modules/task/subagents.py#L1-L14} Files (11): `mapreduce.py`, `modelcheck.py`, `modellist.py`, `modelwords.py`, `subagents.py`, `subcalls.py`, `subpick.py`, `taskagents.py`, `thinkfacts.py`, `thinklevel.py`, `thinkroute.py`.

## Code map: task module: super agent

- **The super agent chat and its home**: The super agent chat: one Copilot chat that the board opens and owns. It only talks to the person about their tasks; it never works. {src:.harness/engine/modules/task/superbrain.py#L1-L22} Files (17): `superaccounts.py`, `superbrain.py`, `superbrief.py`, `supercontext.py`, `superday.py`, `superfacts.py`, `superhome.py`, `superjournal.py`, `superlearn.py`, `superloops.py`, `supermemory.py`, `supernames.py`, `supernotes.py`, `superpreview.py`, `superskills.py`, `superstops.py`, `superview.py`.
- **What the board does for the super agent**: What the board may do itself for one finished turn of the super agent. The agent only proposes (`superact`); this module decides, for each proposal, whether the board presses the button (`do`) or the person does (`card`). {src:.harness/engine/modules/task/superexec.py#L1-L16} Files (8): `superact.py`, `supercand.py`, `superdirect.py`, `superexec.py`, `superprompt.py`, `superroute.py`, `superrun.py`, `superundo.py`.

## Code map: task module: board server and pages

- **The board server**: `task board --serve`: the board as a page on this computer only, with buttons that act. {src:.harness/engine/modules/task/boardserve.py#L1-L37} Files (13): `boardacts.py`, `boardbg.py`, `boardlook.py`, `boardnumbers.py`, `boardpairs.py`, `boardserve.py`, `boardsplash.py`, `boardstream.py`, `boardterm.py`, `boardtopics.py`, `bundlejob.py`, `hostmemo.py`, `pickwindow.py`.
- **The state hub and the pages of a task**: The state hub: the board's rows are computed in one place, kept in memory, and told to readers as numbered events. {src:.harness/engine/modules/task/statehub.py#L1-L32} Files (20): `cmdview.py`, `health.py`, `mdtree.py`, `outview.py`, `rewind.py`, `statehub.py`, `stmtview.py`, `streamindex.py`, `taskboard.py`, `taskdesk.py`, `taskfileedit.py`, `taskfiles.py`, `taskhtml.py`, `taskinbox.py`, `taskparts.py`, `taskrun.py`, `tasksize.py`, `taskstages.py`, `tasksub.py`, `tasktrace.py`.
- **Chats and the link to VS Code**: The link from the board to the agent host that runs the chats. One background thread holds the connection and a cache; a page request only reads the cache. {src:.harness/engine/modules/task/vslink.py#L1-L20} Files (13): `callmatch.py`, `chatask.py`, `chatctx.py`, `chatlink.py`, `chatlive.py`, `chatnew.py`, `chatrounds.py`, `chatsend.py`, `chatstream.py`, `helpchat.py`, `promptsource.py`, `skillsend.py`, `vslink.py`.
- **The Enter screen, setup and the knowledge base windows**: What the Enter screen of the board asks (`/api/ready`, 1.6 B86): is everything the board needs in place? {src:.harness/engine/modules/task/ready.py#L1-L17} Files (7): `companyview.py`, `kbsetup.py`, `kbview.py`, `reachcheck.py`, `ready.py`, `runtimeclean.py`, `setupjob.py`.
- **The board's pages** (`modules/task/web/`): 114 files, of which 5 pages (`board.html`, `desk.html`, `perfpage.html`, `setup.html`, `task.html`), 66 scripts, and style sheets and pictures; `task board --serve` serves them on 127.0.0.1 only {src:.harness/engine/modules/task/boardserve.py#L1-L37}.

## Code map: task module: checks, records and reports

- **Independent checks and the review of how the agent worked**: Independent checks of a task: `[review]=n`. {src:.harness/engine/modules/task/taskreview.py#L1-L30} Files (7): `gatereview.py`, `perfdata.py`, `perfreview.py`, `perfroll.py`, `reviewcheck.py`, `taskreview.py`, `tasksnap.py`.
- **Evidence, run records and reports**: Evidence: every run saved in a task has one number, `E<n>`, whichever way it came: a run the person did (`task run record`), a run the agent did itself (`--run-by agent`), or a test run (`task test record`). {src:.harness/engine/modules/task/evidence.py#L1-L5} Files (8): `callrecord.py`, `evidence.py`, `runrecord.py`, `steps.py`, `task_report.py`, `taskinsight.py`, `testdefects.py`, `testrecord.py`.

## Code map: task module: task life, commands and write-back

- **Write-back to target repositories**: Promote to target repositories: the result of a task goes onto a new branch of each repository. {src:.harness/engine/modules/task/promote_target.py#L1-L20} Files (5): `basesync.py`, `commitmsg.py`, `promote_target.py`, `refs.py`, `taskqueue.py`.
- **The task, its life and its commands**: A task: one agent, a task folder, and two approvals by the person (the plan, the promote). {src:.harness/engine/modules/task/task.py#L1-L15} Files (13): `__init__.py`, `accept.py`, `commands.py`, `common.py`, `handler.py`, `intake.py`, `intakeconvert.py`, `policy.py`, `task.py`, `taskarchive.py`, `taskfork.py`, `tasklife.py`, `taskreopen.py`.

## Code map: observe and evalcheck modules

- **Observe: the log of a session and the numbers read from it**: Observe: one log file per session, and the numbers read from them. Policy: .harness/policies/observe.json. {src:.harness/engine/modules/observe/__init__.py#L1} Files (7): `__init__.py`, `commands.py`, `handler.py`, `kbstats.py`, `policy.py`, `prune.py`, `stats.py`.
- **Evalcheck: fixed scenarios and `eval check`**: Eval: fixed scenarios and `cli eval check`, which judges a finished run from its session log and the files it left. {src:.harness/engine/modules/evalcheck/__init__.py#L1} Files (5): `__init__.py`, `checks.py`, `commands.py`, `handler.py`, `scenario.py`.

## Code map: policies and contracts

Each policy is a JSON file the engine reads; its `description` says what it holds. An override goes in the `.override.json` file of the same name.

- `agents.json`: Model series, so the repository test test\_agent\_series.py can check the agent files. {src:.harness/policies/agents.json#L3}
- `cli.json`: How the CLI prints. output.encoding: `auto` leaves a terminal to Python, and prints UTF-8 on a pipe whose encoding cannot write Chinese (cp1252 on … {src:.harness/policies/cli.json#L3}
- `computer.json`: The recipe for This computer. Empty here: the harness ships none. {src:.harness/policies/computer.json#L3}
- `connections.json`: The connections an agent may make: one place it reaches with the person's sign-in. {src:.harness/policies/connections.json#L3}
- `gate.json`: The gate guards writes and some reads. {src:.harness/policies/gate.json#L3}
- `observe.json`: Call log: one file per session under .harness/runtime/logs/\<surface\>/. {src:.harness/policies/observe.json#L3}
- `target.json`: Target repositories: git repositories outside this folder that a task reads from and promotes into. {src:.harness/policies/target.json#L3}
- `task.json`: Tasks. fetch.max\_files: how many files one `task fetch` may copy. task\_file\_reminder: a prompt that wrote task files but not TASK.md is asked once … {src:.harness/policies/task.json#L3}
- `tools.json`: Tools the harness may need that are not in the Python standard library. python.install\_command: the command your company approves for installing a … {src:.harness/policies/tools.json#L3}
- `user.json`: Who uses this copy of the harness, and in which language it speaks. name: what an agent writes when a file needs the author's name (a change note at … {src:.harness/policies/user.json#L3}

Contracts are the fixed forms other files must follow, in `.harness/contracts/`: the knowledge base standard, the tool pack protocol and the task templates.

- `kb/README.md`: Knowledge base standard, v1: The form every domain of a knowledge base takes, so that code can check it and find what went stale, and an agent can load only what a task needs. … {src:.harness/contracts/kb/README.md#L3}
- `kb/map.md`: The repository map and the toolkit, v1: The map lists every object of the target repositories and every use between them, made by script. `harness kb map` builds it; `kb near`, `kb split` … {src:.harness/contracts/kb/map.md#L3}
- `toolpack/README.md`: Tool pack protocol, v1: A \*\*tool pack\*\* teaches the agent one outside tool (a database, a ticket board, a pipeline service). {src:.harness/contracts/toolpack/README.md#L3}
- `toolpack/connections.md`: Connection list, v1: `<knowledge base>/company/tools/connections.json` lists the places the agent may reach for a team. `harness company sync` copies it to … {src:.harness/contracts/toolpack/connections.md#L3}
- `kb/templates/`: the templates of a knowledge base domain: `architecture.md`, `domain.yaml`, `environment.md`, `exam.md`, `objects/index.jsonl`, `requests.md` {src:.harness/contracts/kb/templates/architecture.md}.
- `templates/super/<en|zh>/`: templates, the same files for each language: `home/README.md`, `skills/report/SKILL.md`, `skills/send-design/template.md`, `skills/send-dev/template.md`, `skills/send-kb/template.md`, `skills/send-other/template.md`, `skills/send-qa/template.md`, `skills/send-rca/template.md`, `skills/send-test/template.md` {src:.harness/contracts/templates/super/en/home/README.md}.
- `templates/task/<en|zh>/`: templates, the same files for each language: `INTAKE.md`, `LOG.md`, `REQ.md`, `TASK.md`, `TODO.md` {src:.harness/contracts/templates/task/en/INTAKE.md}.
- Tool packs that ship with the harness (`.harness/toolpacks/<name>/`, each a folder with a `toolpack.json`, a README and often skills and a type): `ado` {src:.harness/toolpacks/ado/README.md}, `demotracker` {src:.harness/toolpacks/demotracker/README.md}, `sqlserver` {src:.harness/toolpacks/sqlserver/README.md}.

## Code map: agents and skills

An agent file sets a Copilot agent's role, tools and models in its front matter. A skill is a `SKILL.md` whose `description` says when the agent loads it.

- Agent `mapper.agent.md`: The read-only chunk reader. After the user types /generic-mapreduce, the default agent calls several in parallel. Tools: `['read', 'search']`. {src:.github/agents/mapper.agent.md#L3-L7}
- Agent `reviewer.agent.md`: The independent checker. The default agent calls it when the user switches checks on (\[review\]=n). Tools: `['read', 'search', 'execute']`. {src:.github/agents/reviewer.agent.md#L3-L7}
- Agent `super.agent.md`: The talker of the board. The board opens one chat with it each day and sends it a digest of the person's tasks, written by code. Tools: `['read', 'search']`. {src:.github/agents/super.agent.md#L3-L7}
- Agent `taskmain.agent.md`: The main agent of a task's chat, with a short tool list. Never called as a subagent. Tools: `['read', 'search', 'edit', 'execute', 'agent', 'ask_user']`. {src:.github/agents/taskmain.agent.md#L3-L5}
- Agent `worker.agent.md`: The step doer. The default agent calls it once per TODO step, in a task with autorun on or with workers switched on by the person. Tools: `['read', 'search', 'edit', 'execute']`. {src:.github/agents/worker.agent.md#L3-L7}
- Skill `generic-build-new-skill`: Build a new skill from the template, then check and test it; or repair the form of an existing skill without changing what it says. {src:.github/skills/generic-build-new-skill/SKILL.md#L3}
- Skill `generic-capture-knowledge`: Pick out of a task what a future agent would get wrong without it, and draft it as knowledge base entries or skill gotchas for the user to approve. {src:.github/skills/generic-capture-knowledge/SKILL.md#L3}
- Skill `generic-code-standards`: Check the code of a task against the company's code standards and fix what does not comply. {src:.github/skills/generic-code-standards/SKILL.md#L3}
- Skill `generic-evidence-run`: Run a command on an outside system the company listed (a database, a cloud, a job) yourself, save what came back whole as numbered evidence in the … {src:.github/skills/generic-evidence-run/SKILL.md#L3}
- Skill `generic-grill-me`: When anything about a task is unclear, ask the user many questions first, until no blind spot is left and the user has confirmed, and only then start. {src:.github/skills/generic-grill-me/SKILL.md#L3}
- Skill `generic-impact-analysis`: Find everything a change touches before the plan is written: one search of every target repository and the knowledge base for the names being changed … {src:.github/skills/generic-impact-analysis/SKILL.md#L3}
- Skill `generic-kb-domains`: Map the target repositories by script (every job, package, procedure, table and who uses what) and propose how to cut the code base into knowledge … {src:.github/skills/generic-kb-domains/SKILL.md#L3}
- Skill `generic-kb-learn-batch`: Learn the next batch of a domain in its learn task (plan approved): read the code of each object bottom up, write its card (interface, logic, traps … {src:.github/skills/generic-kb-learn-batch/SKILL.md#L3}
- Skill `generic-kb-learn-plan`: Plan the learning of one knowledge base domain from zero, in one kb task for the whole domain: check the entry points in the map, let kb order work … {src:.github/skills/generic-kb-learn-plan/SKILL.md#L3}
- Skill `generic-kb-learn-synthesize`: After the batches of a domain are learned: write architecture.md (purpose, flows, key data, where to start, traps, limits) from the paths kb flows … {src:.github/skills/generic-kb-learn-synthesize/SKILL.md#L3}
- Skill `generic-kb-migrate`: Move a knowledge base domain built before the harness standard (domain.yaml that lists objects, objects/indexes.json) into the standard form, by a … {src:.github/skills/generic-kb-migrate/SKILL.md#L3}
- Skill `generic-kb-refresh`: Bring the cards of a knowledge base domain back in line with the code after the code changed: read only what changed in each source (kb stale --diff) … {src:.github/skills/generic-kb-refresh/SKILL.md#L3}
- Skill `generic-kb-toolkit-audit`: Measure how right the repository map is before anything is learned from it: kb audit picks a sample of objects of every type, you read their code … {src:.github/skills/generic-kb-toolkit-audit/SKILL.md#L3}
- Skill `generic-kb-toolkit-build`: Build the toolkit of an approved TOOLKIT-DESIGN.md: the extractors, toolkit.json and facts.jsonl, tried on the real repositories with harness kb map … {src:.github/skills/generic-kb-toolkit-build/SKILL.md#L3}
- Skill `generic-kb-toolkit-design`: Design the toolkit that lets harness kb map read this company's own code: look at what the repositories hold (kb survey and sample files), decide … {src:.github/skills/generic-kb-toolkit-design/SKILL.md#L3}
- Skill `generic-kb-translate`: Translate a knowledge base (or part of it) from Simplified Chinese to English, in the house style, with one glossary for every file and a script that … {src:.github/skills/generic-kb-translate/SKILL.md#L3}
- Skill `generic-mapreduce`: Split a job that needs a lot of reading into parts, hand them in parallel to read-only subagents (mappers), get a summary with sources from each, then … {src:.github/skills/generic-mapreduce/SKILL.md#L3}
- Skill `generic-req-review`: Read the intake a person put in REQ/ (INTAKE.md and the converted business files), write REQ.md from it, check it against the knowledge base, and list … {src:.github/skills/generic-req-review/SKILL.md#L3}
- Skill `generic-test-guide`: After a development task is written back and the PR is up: open a test task, write TEST-GUIDE.md (what to run in DEV, IST and UAT, with expected … {src:.github/skills/generic-test-guide/SKILL.md#L3}
- Skill `generic-workflow-build`: Build the skills of an approved WORKFLOW-DESIGN.md: unit skills and one orchestration skill, scripts for the deterministic steps with tests against … {src:.github/skills/generic-workflow-build/SKILL.md#L3}
- Skill `generic-workflow-design`: Design an agentic workflow from a repeated manual development routine, without building it: learn from the user's description, 2-3 finished examples … {src:.github/skills/generic-workflow-design/SKILL.md#L3}
- Skill `harness-admin`: Extend or debug the harness itself: change hooks, policies, the engine, agents or skills; read reports and logs; find the root cause when a hook … {src:.github/skills/harness-admin/SKILL.md#L3}
- Skill `harness-agent-performance-review`: Agent Performance Review: reason over how the agent of one task spent its time and Credits, find the waste, trace each waste back to what caused it … {src:.github/skills/harness-agent-performance-review/SKILL.md#L3}
- Skill `harness-autorun`: autorun (beta): the default agent only schedules: a worker does one TODO step per call, the work is checked at checkpoints, a step it cannot settle is … {src:.github/skills/harness-autorun/SKILL.md#L3}
- Skill `harness-help`: Answer a question about using this harness (the board, tasks, approvals, autorun, Credits, the knowledge base, settings, an error it showed) from its … {src:.github/skills/harness-help/SKILL.md#L3}
- Skill `harness-my-task`: Open a task, go on with a task, switch tasks, raise the tier of a task. {src:.github/skills/harness-my-task/SKILL.md#L3}
- Skill `harness-reinstall`: After the user got a new copy of the harness (an upgrade, a fresh clone), carry what only their machine holds from the old copy to the new one: tasks … {src:.github/skills/harness-reinstall/SKILL.md#L3}
- Skill `harness-rookie-new-knowledgebase`: Guide a user who knows nothing about knowledge bases through building one from their own code, step by step: kb status says where they stand, each … {src:.github/skills/harness-rookie-new-knowledgebase/SKILL.md#L3}
- Skill `harness-super-read`: Only for the super agent of the board (its messages start with /harness-super): read one task's own files when the brief in the message does not … {src:.github/skills/harness-super-read/SKILL.md#L3}
- Skill `harness-task-fork`: Start the next task from a task that is done: RCA to development, development to test (all environments in one test task), test with defects to … {src:.github/skills/harness-task-fork/SKILL.md#L3}

The text rules are files the model is asked to follow; no code enforces them by itself:

- `AGENTS.md`: This file holds only the rules every agent must follow. The details are in the matching instruction, skill or policy file. {src:AGENTS.md#L3}
- `.github/copilot-instructions.md`: The core rules are in \[AGENTS.md\](../AGENTS.md). This file adds what applies while you run. {src:.github/copilot-instructions.md#L3}
- `.github/instructions/agents.instructions.md`: Rules for writing and changing GitHub Copilot custom agents (.agent.md) Applies to `.github/agents/**/*.agent.md`. {src:.github/instructions/agents.instructions.md#L2}
- `.github/instructions/knowledgebase.instructions.md`: How to read the knowledge base for a task, how to keep it true, and its standard form. Applies to `knowledge-base/**`. {src:.github/instructions/knowledgebase.instructions.md#L2}
- `.github/instructions/skills.instructions.md`: Guidelines for creating high-quality Agent Skills for GitHub Copilot Applies to `.github/skills/**/SKILL.md`. {src:.github/instructions/skills.instructions.md#L2}
- `.github/instructions/workspace.instructions.md`: Rules for reading and writing files in .workspace/ Applies to `.workspace/**`. {src:.github/instructions/workspace.instructions.md#L2}
- `.harness/standards/code-standards.md`: This file ships empty. {src:.harness/standards/code-standards.md#L3}
