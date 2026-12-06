---
title: Test map
subject: Test map
layer: reference
file: 33 Test map
harness_tag: 731539ee
course: Basic 06 · A prompt cannot stop a dangerous action: a harness can | AI Exploration > 3 Courses > Basic > basic-06-prompt-cannot-stop.pdf
---

## Test map: what this file holds

The test map lists every test file of the harness at version 731539ee: what each one checks, in the words of its own module docstring, the number of tests in it, and the names of its test classes turned into plain phrases. It answers "is X tested" and "where is the test for Y". There are 241 test files with 6892 test methods under `.harness/tests/`, and fixed scenarios with recorded hook input under `.harness/eval/`. A docstring often starts with the version (like 1.7.38) or the internal item (like B71 or M15-4) that added the tests.

## Test map: the tests that guard the whole

Most test files check one part of the harness. A few check the harness as a whole: every document, every shipped Python file, every engine import, every spelling of a dangerous call, every command only a person may run. A change anywhere can break them, so they are what stops a change in one place from quietly breaking a promise made in another. They are listed here, each with what it guarantees, and again under their area below.

- `test_docs.py`: the README and `docs/` agree with the code. Every relative link has a target, every command a document shows runs, every policy field the reference names exists and every top-level policy field is documented, every hook event and task template is listed, and the launcher scripts work {src:.harness/tests/test_docs.py#L1-L6} {src:.harness/tests/test_docs.py#L182-L191}.
- `test_old_python.py`: every Python file the repository ships, tool pack scripts included, loads on Python 3.9. It refuses the f-string forms only Python 3.12 reads, after one such form in 1.7.38 kept the harness from starting on a work computer {src:.harness/tests/test_old_python.py#L1-L3} {src:.harness/tests/test_old_python.py#L59-L70}.
- `test_doctor.py`, three tests on the engine as a whole: the engine imports only the Python standard library and its own packages, so nothing has to be installed {src:.harness/tests/test_doctor.py#L999-L1017}; a module imports only `core/` and itself, never another module or the adapters {src:.harness/tests/test_doctor.py#L1019-L1030}; every file under `.github/` and `.harness/` that git tracks is on a list of `registry.json`, so no file escapes `harness doctor` {src:.harness/tests/test_doctor.py#L991-L997}.
- `test_gate_redteam.py`: the red team of the gate. 96 ways of writing a call to the SQL Server sample type (case, comments, brackets, included script files, batch separators and more), each with the answer the gate must give: pass, ask or refuse. Every row must get its answer, the test requires at least 80 rows with all three answers, and a sample of the rows goes through the real hook with the same result {src:.harness/tests/test_gate_redteam.py#L1-L3} {src:.harness/tests/test_gate_redteam.py#L149-L187}.
- `test_task.py`, `test_only_a_person_at_a_terminal_approves`: approving the plan and confirming the requirement are refused when the command is not typed by a person in a terminal, and `confirm-req`, `approve-plan`, `approve-promote` and `recover` in a terminal call of the agent are denied by the hook {src:.harness/tests/test_task.py#L173-L180}.
- `test_c13_f2.py`, the commands only a person may run: every spelling of `harness task close` (quotes, a variable, `bash -c`, `python3 -m cli`, a here-document) is denied and names `harness task deliver` instead; a harness call the gate cannot read (`xargs`, `$(...)`, a one-line interpreter) is denied; `approve-plan`, `confirm-req`, `approve-promote`, `approve-action`, `admin on`, `allow` and `review set` are read the same way; and the harness commands an agent runs stay free {src:.harness/tests/test_c13_f2.py#L1545-L1579}.

## Test map: how the tests are run

The harness tests are plain Python `unittest`, standard library only: `python3 -m unittest discover -s .harness/tests` on macOS and Linux, `python -m unittest discover -s .harness/tests` on Windows {src:.harness/INDEX.md#L145} {src:.github/skills/harness-rookie-wondering/references/14-internals.md#L99}. The tests run `hook.py` and `cli.py` as real subprocesses with `HARNESS_ROOT` pointing at a temporary folder, so a test goes through the real hook entry point {src:.harness/tests/support.py#L1}. They use recorded hook input from real Copilot sessions as samples, and run in Chinese by default; `test_language.py` checks that English works end to end {src:.github/skills/harness-rookie-wondering/references/14-internals.md#L99}. An admin who changes `.harness/engine/`, a policy or the hook configuration is told to run `harness doctor` and the tests after each change, and to add a test for a change of behaviour {src:.github/skills/harness-admin/SKILL.md#L25}. 

The eval scenarios are different: `harness eval show` gives a prompt that a person runs once in a real Copilot chat, and `harness eval check` judges from the log and the files left behind whether it went right, with no model giving the score {src:docs/02-features.md#L405}.

## Test map: shared helpers (not tests)

- `evalsynth.py`: Synthetic inputs for the eval … {src:.harness/tests/evalsynth.py#L1-L5}
- `support.py`: Shared test helpers. {src:.harness/tests/support.py#L1}
- `taskcase.py`: Shared bases for the task tests: a … {src:.harness/tests/taskcase.py#L1-L4}

## Test map: fixes from the 1.7.38 test rounds (C12, C13)

- `test_c12_fb.py` (42 tests): 1.7.38, the fixes after the … {src:.harness/tests/test_c12_fb.py#L1} Checks: approved card; unknown command; real ado pack; pinned files; words to the agent; waiting for a person is not tool time; find by environment; board closes by itself; footer of the live tab; the hooks probe does not overwrite the boards answer; and 2 more.
- `test_c12_fc.py` (21 tests): 1.7.38, the last fixes after the … {src:.harness/tests/test_c12_fc.py#L1} Checks: no shipped knowledge base; doctor keeps no reach state; script and statement card; seen in view; report counts held apart; small things.
- `test_c12_fd.py` (32 tests): 1.7.38, the last fixes after the … {src:.harness/tests/test_c12_fd.py#L1} Checks: script file; input declaration; words; held is not refused; hover table.
- `test_c13_d4.py` (63 tests): 1.7.38, C13 block D4: the items the … {src:.harness/tests/test_c13_d4.py#L1-L2} Checks: broken pack; repo script; ado web call; send to folder; the agent closes nothing; accept with held calls; approvals wake the agent; test with no answer keeps the sign in; identity note; long options and read count; and 1 more.
- `test_c13_d5.py` (22 tests): 1.7.38, wording and board changes … {src:.harness/tests/test_c13_d5.py#L1} Checks: verb in chinese only; own connection form; all connections; old code; button label; held card; held line on two systems; task link icon.
- `test_c13_f1.py` (89 tests): 1.7.38, C13 block F1: what the hand … {src:.harness/tests/test_c13_f1.py#L1} Checks: unreadable pack; unknown type key; unknown kind; waiting calls are kept; too many waiting at the gate; accept lists every call; close asks about waiting calls; waiting calls tell apart; void words; line on two systems; and 10 more.
- `test_c13_f2.py` (146 tests): 1.7.38, C13 block F2: the holes the … {src:.harness/tests/test_c13_f2.py#L1-L4} Checks: unpinned server; normal use; normal use off; az; pin read; same line; wrap name; wrapper; other program; broken list; and 11 more.
- `test_c13_f3.py` (71 tests): 1.7.38, C13 block F3: what is left … {src:.harness/tests/test_c13_f3.py#L1-L2} Checks: sync on start; board start syncs; sync now shows at once; upgrade docs; call held with the delivery; task record words; live words; ask reason; model and effort; batch code; and 5 more.
- `test_c13_fr.py` (103 tests): 1.7.38, C13 block FR: what the … {src:.harness/tests/test_c13_fr.py#L1} Checks: batch box; broken refuse list first; broken connection list; engine cannot load; integrity; script run; broken state and registry; text runner; broken packs file; call line and as; and 8 more.
- `test_c13_fr2.py` (68 tests): 1.7.38, C13 FR2. {src:.harness/tests/test_c13_fr2.py#L1-L5} Checks: as rca; as broken; home folder; build tool; script target; normal work; launcher; hook start doctor; integrity words; find fault; and 3 more.
- `test_c13_fr3.py` (31 tests): 1.7.38, C13 FR3 (the retest … {src:.harness/tests/test_c13_fr3.py#L1-L9} Checks: hook mirror; as shape; shell list; here document quote; dialect; argparse agreement; shell word.
- `test_c13_sql.py` (18 tests): 1.7.38: the sample SQL Server type … {src:.harness/tests/test_c13_sql.py#L1-L3} Checks: dev asks instead of refusing; opened passes; other environments; script variables; retest holes; fed through another program.

## Test map: hook extension, hook speed and the deadline of a hook

- `test_doctor_hooks.py` (51 tests): 1.8.58 (hook speed): what … {src:.harness/tests/test_doctor_hooks.py#L1}
- `test_extension.py` (25 tests): The harness Copilot extension … {src:.harness/tests/test_extension.py#L1-L5}
- `test_hookconcurrent.py` (24 tests): Judgments that run at once in one … {src:.harness/tests/test_hookconcurrent.py#L1-L12}
- `test_hookdeadline.py` (45 tests): The hook answers before Copilot … {src:.harness/tests/test_hookdeadline.py#L1-L6}
- `test_hookequiv.py` (6 tests): One judgment, two ways in (hook … {src:.harness/tests/test_hookequiv.py#L1-L22}
- `test_hookserve.py` (154 tests): The board's judging service for … {src:.harness/tests/test_hookserve.py#L1-L7}
- `test_hooktimes.py` (11 tests): Stage timings of a hook call … {src:.harness/tests/test_hooktimes.py#L1-L4}
- `test_judgeguard.py` (34 tests): The guard of the board's own chats … {src:.harness/tests/test_judgeguard.py#L1}
- `test_keyguard.py` (41 tests): 1.8.58 (hook speed, red team F2 and … {src:.harness/tests/test_keyguard.py#L1-L2}
- `test_keyguard_fuzz.py` (20 tests): Hook speed round 3 (red team N1): a … {src:.harness/tests/test_keyguard_fuzz.py#L1-L8}
- `test_oldhooks.py` (10 tests): Stage 2 of the hook extension: the … {src:.harness/tests/test_oldhooks.py#L1-L2}
- `test_once.py` (9 tests): Values worked out once in the … {src:.harness/tests/test_once.py#L1-L6}
- `test_postmatch.py` (14 tests): Hook speed: which tools the post … {src:.harness/tests/test_postmatch.py#L1-L4}
- `test_procenv.py` (31 tests): `core/procenv.py`: the environment … {src:.harness/tests/test_procenv.py#L1-L10}
- `test_statemerge.py` (31 tests): `core.state.merge_changes` and … {src:.harness/tests/test_statemerge.py#L1}
- `test_treewatch.py` (31 tests): The two checks that do not walk the … {src:.harness/tests/test_treewatch.py#L1-L5}

## Test map: speed: the meter, the file cache and the pace of the board

- `test_filecache.py` (83 tests): 1.8.25: the board server reads a … {src:.harness/tests/test_filecache.py#L1}
- `test_hubscan.py` (28 tests): 1.9.x: the safety-net scan of the … {src:.harness/tests/test_hubscan.py#L1-L4}
- `test_meter.py` (21 tests): The meter of the board process … {src:.harness/tests/test_meter.py#L1-L2}
- `test_notify.py` (12 tests): 1.9.x: core/notify.py: listeners in … {src:.harness/tests/test_notify.py#L1}
- `test_pace.py` (7 tests): How slow this computer is (1.8.15) … {src:.harness/tests/test_pace.py#L1}
- `test_pace_limits.py` (11 tests): The time limits of the launcher … {src:.harness/tests/test_pace_limits.py#L1}
- `test_speed.py` (16 tests): `harness speed` (core/speed.py) … {src:.harness/tests/test_speed.py#L1}
- `test_speedhist.py` (11 tests): `harness speed`, the history part … {src:.harness/tests/test_speedhist.py#L1}
- `test_speedhost.py` (12 tests): `core.speedhost`: what is slow on … {src:.harness/tests/test_speedhost.py#L1}
- `test_speednet.py` (10 tests): `harness speed` network and VS Code … {src:.harness/tests/test_speednet.py#L1}
- `test_statehub.py` (125 tests): 1.9.x: the state hub … {src:.harness/tests/test_statehub.py#L1}
- `test_streamindex.py` (14 tests): The position index of a task's … {src:.harness/tests/test_streamindex.py#L1}

## Test map: autorun

- `test_autorun.py` (45 tests): autorun (beta): a person turns it … {src:.harness/tests/test_autorun.py#L1}
- `test_autorun_board.py` (13 tests): autorun 1.8, step 9: the Start … {src:.harness/tests/test_autorun_board.py#L1-L4}
- `test_autorun_hooks.py` (34 tests): autorun, step 3: the worker call … {src:.harness/tests/test_autorun_hooks.py#L1}
- `test_autorun_relay.py` (27 tests): autorun 1.8, steps 7 and 8: the … {src:.harness/tests/test_autorun_relay.py#L1-L4}
- `test_autorun_spend.py` (17 tests): autorun spend limit (1.8.0, step … {src:.harness/tests/test_autorun_spend.py#L1}

## Test map: super agent

- `test_companion.py` (10 tests): The pop-out of the super agent view … {src:.harness/tests/test_companion.py#L1-L2}
- `test_gate_super.py` (10 tests): 1.8.1: the super agent chat. {src:.harness/tests/test_gate_super.py#L1}
- `test_superaccounts.py` (20 tests): What an answer cost and who gave it … {src:.harness/tests/test_superaccounts.py#L1}
- `test_superact.py` (42 tests): Proposals of the super agent … {src:.harness/tests/test_superact.py#L1}
- `test_superbrain.py` (82 tests): The super agent chat (1.8.1, steps … {src:.harness/tests/test_superbrain.py#L1}
- `test_superbrief.py` (12 tests): The brief of one task for the super … {src:.harness/tests/test_superbrief.py#L1}
- `test_supercand.py` (25 tests): Who the person means … {src:.harness/tests/test_supercand.py#L1}
- `test_supercards.py` (24 tests): Step 9b of the super agent rework … {src:.harness/tests/test_supercards.py#L1-L2}
- `test_supercenter.py` (13 tests): Super agent rework, step 9: the … {src:.harness/tests/test_supercenter.py#L1-L2}
- `test_supercontext.py` (34 tests): What the super agent's chat is … {src:.harness/tests/test_supercontext.py#L1-L2}
- `test_superday.py` (17 tests): While the person was away, one day … {src:.harness/tests/test_superday.py#L1}
- `test_superdirect.py` (56 tests): A direct message to a task from the … {src:.harness/tests/test_superdirect.py#L1-L2}
- `test_superexec.py` (39 tests): What the board may do itself for … {src:.harness/tests/test_superexec.py#L1}
- `test_superfacts.py` (22 tests): The facts of the super agent view … {src:.harness/tests/test_superfacts.py#L1}
- `test_superfeed.py` (20 tests): What the super agent view draws … {src:.harness/tests/test_superfeed.py#L1-L2}
- `test_superflow.py` (5 tests): From the person's words to a … {src:.harness/tests/test_superflow.py#L1-L3}
- `test_superhome.py` (27 tests): The home of the super agent … {src:.harness/tests/test_superhome.py#L1}
- `test_superjournal.py` (17 tests): The journal of the super agent … {src:.harness/tests/test_superjournal.py#L1}
- `test_superlearn.py` (54 tests): The super agent learns by itself … {src:.harness/tests/test_superlearn.py#L1}
- `test_superloops.py` (28 tests): The follow-up book of the super … {src:.harness/tests/test_superloops.py#L1-L2}
- `test_supermemory.py` (32 tests): The super agent changes its own … {src:.harness/tests/test_supermemory.py#L1}
- `test_supernotes.py` (16 tests): The notes of the super agent … {src:.harness/tests/test_supernotes.py#L1}
- `test_superpage2.py` (17 tests): The page of the super agent, step … {src:.harness/tests/test_superpage2.py#L1-L3}
- `test_superpreview.py` (24 tests): The short look at a task's plan or … {src:.harness/tests/test_superpreview.py#L1}
- `test_superprompt.py` (21 tests): The message to a task … {src:.harness/tests/test_superprompt.py#L1}
- `test_superreport.py` (24 tests): The report turn of the super agent … {src:.harness/tests/test_superreport.py#L1}
- `test_superroute.py` (30 tests): Asking a task from the super agent … {src:.harness/tests/test_superroute.py#L1}
- `test_superrun.py` (26 tests): Running one finished turn of the … {src:.harness/tests/test_superrun.py#L1}
- `test_superskills.py` (14 tests): One way to find a skill file of the … {src:.harness/tests/test_superskills.py#L1}
- `test_superstops.py` (31 tests): The stop summary of the super agent … {src:.harness/tests/test_superstops.py#L1}
- `test_superundo.py` (43 tests): Hold, undo and redo of what the … {src:.harness/tests/test_superundo.py#L1}
- `test_superview.py` (34 tests): The super agent view (1.8.1): the … {src:.harness/tests/test_superview.py#L1}
- `test_workbench.py` (33 tests): The super agent workbench … {src:.harness/tests/test_workbench.py#L1-L2}

## Test map: gate and guardrails

- `test_admin.py` (20 tests): Admin mode: a person switches it on … {src:.harness/tests/test_admin.py#L1-L4}
- `test_breaker.py` (16 tests): Deny circuit breaker: the same deny … {src:.harness/tests/test_breaker.py#L1}
- `test_gate.py` (54 tests): Gate: guardrail files, the write … {src:.harness/tests/test_gate.py#L1}
- `test_gate_approval.py` (31 tests): git commands and `approve-command` … {src:.harness/tests/test_gate_approval.py#L1}
- `test_gate_ask.py` (12 tests): 1.8.2: a question to a task. {src:.harness/tests/test_gate_ask.py#L1}
- `test_gate_dynamic.py` (22 tests): Hook speed round 3, red team: a … {src:.harness/tests/test_gate_dynamic.py#L1-L12}
- `test_gate_external.py` (41 tests): External actions: a company lists … {src:.harness/tests/test_gate_external.py#L1}
- `test_gate_git.py` (16 tests): Gate and `.git`: an agent never … {src:.harness/tests/test_gate_git.py#L1-L4}
- `test_gate_lists.py` (25 tests): 1.7.38, C12: a call to a type with … {src:.harness/tests/test_gate_lists.py#L1-L2}
- `test_gate_redteam.py` (3 tests): 1.7.38, C12: the red team of the … {src:.harness/tests/test_gate_redteam.py#L1-L3}
- `test_gate_sqlserver.py` (4 tests): 1.7.38, C12: the lists of the … {src:.harness/tests/test_gate_sqlserver.py#L1-L3}
- `test_gatereview.py` (18 tests): Gate blocks in the report of a task … {src:.harness/tests/test_gatereview.py#L1}
- `test_outbox.py` (24 tests): The outbox: a write to an outside … {src:.harness/tests/test_outbox.py#L1}
- `test_wait.py` (35 tests): `harness wait` (1.7.5): one … {src:.harness/tests/test_wait.py#L1}

## Test map: hook entry, adapters and engine core

- `test_adapters.py` (22 tests): adapters/: recorded Copilot (SDK) … {src:.harness/tests/test_adapters.py#L1}
- `test_ahp.py` (45 tests): `core/ahp.py` (1.6): frames, the … {src:.harness/tests/test_ahp.py#L1}
- `test_copilot_sdk.py` (39 tests): Copilot (SDK) sessions, from the … {src:.harness/tests/test_copilot_sdk.py#L1}
- `test_core.py` (36 tests): core/: schema, config merge … {src:.harness/tests/test_core.py#L1}
- `test_language.py` (24 tests): The language switch: `user.json` … {src:.harness/tests/test_language.py#L1-L5}
- `test_old_python.py` (2 tests): The harness runs on Python 3.9 or … {src:.harness/tests/test_old_python.py#L1-L3}
- `test_pinpython.py` (5 tests): 1.5.46: the Python the `harness` … {src:.harness/tests/test_pinpython.py#L1}
- `test_render.py` (12 tests): core/render.py and the CLI's choice … {src:.harness/tests/test_render.py#L1}
- `test_replay.py` (11 tests): Replay the recorded Copilot (SDK) … {src:.harness/tests/test_replay.py#L1}
- `test_reply.py` (2 tests): `[ZH]` and `[EN]` in a prompt: the … {src:.harness/tests/test_reply.py#L1}
- `test_statements.py` (31 tests): 1.7.38: free text cut into … {src:.harness/tests/test_statements.py#L1}
- `test_winretry.py` (7 tests): A work PC (2026-11-17): Windows … {src:.harness/tests/test_winretry.py#L1-L2}

## Test map: outside systems, connections and tool packs

- `test_computer_recipe.py` (6 tests): The company's recipe for this … {src:.harness/tests/test_computer_recipe.py#L1}
- `test_connection_find.py` (20 tests): 1.7.38: the agent finds a … {src:.harness/tests/test_connection_find.py#L1-L2}
- `test_connections.py` (40 tests): Servers and the person's identities … {src:.harness/tests/test_connections.py#L1}
- `test_connlayers.py` (17 tests): Which step of a connection broke … {src:.harness/tests/test_connlayers.py#L1}
- `test_launchenv.py` (24 tests): This computer (1.7.11): the tool … {src:.harness/tests/test_launchenv.py#L1}
- `test_open_connection.py` (16 tests): 1.7.38: a held write's card offers … {src:.harness/tests/test_open_connection.py#L1}
- `test_reach.py` (8 tests): Can the agent reach each … {src:.harness/tests/test_reach.py#L1}
- `test_readyitems.py` (19 tests): What the company brings and what is … {src:.harness/tests/test_readyitems.py#L1}
- `test_toolpacks.py` (152 tests): Tool packs (1.7.12): one folder per … {src:.harness/tests/test_toolpacks.py#L1}

## Test map: knowledge base and company content

- `test_company.py` (51 tests): The company's content in the … {src:.harness/tests/test_company.py#L1}
- `test_companyview.py` (21 tests): The Company tab of the knowledge … {src:.harness/tests/test_companyview.py#L1}
- `test_domainskills.py` (8 tests): Domain skills in the knowledge … {src:.harness/tests/test_domainskills.py#L1}
- `test_kb.py` (19 tests): The knowledge base as a target … {src:.harness/tests/test_kb.py#L1-L4}
- `test_kbatlas.py` (6 tests): The map of the domains: what it … {src:.harness/tests/test_kbatlas.py#L1}
- `test_kbaudit.py` (7 tests): How right is the map: `kb audit` … {src:.harness/tests/test_kbaudit.py#L1}
- `test_kbdetail.py` (12 tests): What the knowledge base window … {src:.harness/tests/test_kbdetail.py#L1}
- `test_kbextract.py` (4 tests): Running a toolkit's extractors … {src:.harness/tests/test_kbextract.py#L1}
- `test_kblearn.py` (20 tests): Learning a domain from the map … {src:.harness/tests/test_kblearn.py#L1}
- `test_kbmap.py` (38 tests): The repository map: the sample SQL … {src:.harness/tests/test_kbmap.py#L1}
- `test_kbmigrate.py` (5 tests): `kb migrate`: a domain of before … {src:.harness/tests/test_kbmigrate.py#L1}
- `test_kbsetup.py` (6 tests): `target init-kb`: a knowledge base … {src:.harness/tests/test_kbsetup.py#L1}
- `test_kbstatus.py` (17 tests): Where building the knowledge base … {src:.harness/tests/test_kbstatus.py#L1}
- `test_kbstd.py` (26 tests): The knowledge base standard v1: the … {src:.harness/tests/test_kbstd.py#L1}
- `test_kbtranslate.py` (4 tests): The check script of … {src:.harness/tests/test_kbtranslate.py#L1}
- `test_kbupdate.py` (15 tests): Update the knowledge base from a … {src:.harness/tests/test_kbupdate.py#L1}
- `test_skillboard.py` (9 tests): What skills show on the board … {src:.harness/tests/test_skillboard.py#L1}
- `test_standards.py` (6 tests): The company's code standards: when … {src:.harness/tests/test_standards.py#L1}

## Test map: target repositories and write-back

- `test_basesync.py` (8 tests): 1.5.39: before the first fetch of a … {src:.harness/tests/test_basesync.py#L1}
- `test_promote.py` (53 tests): promote into target repositories … {src:.harness/tests/test_promote.py#L1-L4}
- `test_promote_delete.py` (11 tests): promote can delete files … {src:.harness/tests/test_promote_delete.py#L1}
- `test_refs.py` (13 tests): `target refs`: one search for the … {src:.harness/tests/test_refs.py#L1}
- `test_targets.py` (35 tests): Target repositories: target.json … {src:.harness/tests/test_targets.py#L1-L4}
- `test_writeback_loose_ends.py` (26 tests): 1.5.29: what a write-back leaves … {src:.harness/tests/test_writeback_loose_ends.py#L1-L2}

## Test map: board and link to VS Code chats

- `test_actbehind.py` (11 tests): A slow approval must not block the … {src:.harness/tests/test_actbehind.py#L1-L2}
- `test_approval_wake.py` (30 tests): 1.7.38: what the board does with … {src:.harness/tests/test_approval_wake.py#L1-L3}
- `test_board_embed.py` (4 tests): The task page inside the board's … {src:.harness/tests/test_board_embed.py#L1}
- `test_board_enter.py` (89 tests): The Enter screen of the board … {src:.harness/tests/test_board_enter.py#L1}
- `test_board_framehead.py` (6 tests): The waiting overlay of a task frame … {src:.harness/tests/test_board_framehead.py#L1-L3}
- `test_board_look.py` (6 tests): The look of the pages (1.6.12): the … {src:.harness/tests/test_board_look.py#L1}
- `test_board_newtask.py` (20 tests): New task, second round (1.6.18) … {src:.harness/tests/test_board_newtask.py#L1-L2}
- `test_board_parts.py` (33 tests): The task page in parts (1.9.x … {src:.harness/tests/test_board_parts.py#L1-L3}
- `test_board_patch.py` (61 tests): The patch after the first hand test … {src:.harness/tests/test_board_patch.py#L1-L2}
- `test_board_pending.py` (13 tests): The person's own acts are drawn … {src:.harness/tests/test_board_pending.py#L1-L4}
- `test_board_protocol.py` (29 tests): The board's front end keeps to one … {src:.harness/tests/test_board_protocol.py#L1-L16}
- `test_board_reply.py` (75 tests): The reply panel as a person uses it … {src:.harness/tests/test_board_reply.py#L1}
- `test_board_shell.py` (22 tests): The fixed controls of the board and … {src:.harness/tests/test_board_shell.py#L1}
- `test_board_status.py` (8 tests): The status marks of the list and … {src:.harness/tests/test_board_status.py#L1-L2}
- `test_board_store.py` (35 tests): store.js and actions.js (1.9.x) … {src:.harness/tests/test_board_store.py#L1-L2}
- `test_board_task_shell.py` (26 tests): The shell of the task page … {src:.harness/tests/test_board_task_shell.py#L1-L2}
- `test_board_views.py` (11 tests): The views take a task's state from … {src:.harness/tests/test_board_views.py#L1-L3}
- `test_board_wall.py` (56 tests): The wallpaper and the 3D background … {src:.harness/tests/test_board_wall.py#L1-L2}
- `test_boardacts.py` (39 tests): 1.9.x, delivery 3a: calls with a … {src:.harness/tests/test_boardacts.py#L1}
- `test_boardbackground.py` (32 tests): The board in the background … {src:.harness/tests/test_boardbackground.py#L1}
- `test_boardlook.py` (37 tests): 1.9.x: which pages look at the … {src:.harness/tests/test_boardlook.py#L1-L2}
- `test_boardpairs.py` (13 tests): 1.8.11: pairings survive a restart … {src:.harness/tests/test_boardpairs.py#L1}
- `test_boardserve.py` (43 tests): `task board --serve`: the board on … {src:.harness/tests/test_boardserve.py#L1}
- `test_boardstream.py` (80 tests): 1.9.x: the change stream of the … {src:.harness/tests/test_boardstream.py#L1}
- `test_boardterm.py` (24 tests): The Terminal window of the board … {src:.harness/tests/test_boardterm.py#L1}
- `test_boardtopics.py` (45 tests): 1.9.x: the side topics of the … {src:.harness/tests/test_boardtopics.py#L1-L2}
- `test_boardwaits.py` (34 tests): 1.8.5: the board between "sent" and … {src:.harness/tests/test_boardwaits.py#L1}
- `test_callview.py` (8 tests): One window for a held call … {src:.harness/tests/test_callview.py#L1-L2}
- `test_chatask.py` (55 tests): Allow, deny and answer from the … {src:.harness/tests/test_chatask.py#L1-L5}
- `test_chatask_sub.py` (6 tests): A tool confirmation inside a … {src:.harness/tests/test_chatask_sub.py#L1-L3}
- `test_chatctx.py` (30 tests): The context meter and the compact … {src:.harness/tests/test_chatctx.py#L1}
- `test_chatlive.py` (91 tests): The Live tab and the reply panel … {src:.harness/tests/test_chatlive.py#L1}
- `test_chatnew.py` (71 tests): The board makes a task (1.6): the … {src:.harness/tests/test_chatnew.py#L1-L2}
- `test_chatrounds.py` (23 tests): The rounds of a task's chat … {src:.harness/tests/test_chatrounds.py#L1}
- `test_chatsend.py` (44 tests): What the board says to the chat of … {src:.harness/tests/test_chatsend.py#L1}
- `test_chatstream.py` (34 tests): The stream of a task's chats … {src:.harness/tests/test_chatstream.py#L1}
- `test_cmdview.py` (6 tests): The layout of a command for the … {src:.harness/tests/test_cmdview.py#L1}
- `test_deskscripts.py` (21 tests): 1.8.9: the Scripts tab of the task … {src:.harness/tests/test_deskscripts.py#L1}
- `test_fusion.py` (10 tests): Copilot Fusion on the board … {src:.harness/tests/test_fusion.py#L1}
- `test_headclear.py` (1 tests): 1.8.25: the page header keeps clear … {src:.harness/tests/test_headclear.py#L1-L2}
- `test_health.py` (55 tests): Health rules and the Trace tab … {src:.harness/tests/test_health.py#L1}
- `test_intents.py` (28 tests): 1.9.x, step 51: one intent layer in … {src:.harness/tests/test_intents.py#L1-L8}
- `test_linklanes.py` (27 tests): 1.8.7: the link to VS Code never … {src:.harness/tests/test_linklanes.py#L1-L2}
- `test_motion.py` (8 tests): 1.8.34: how the first-run screens … {src:.harness/tests/test_motion.py#L1-L4}
- `test_outview.py` (7 tests): The layout of a run's output for … {src:.harness/tests/test_outview.py#L1}
- `test_page_assets.py` (12 tests): 1.8.25: the pages the board server … {src:.harness/tests/test_page_assets.py#L1}
- `test_reopen_page.py` (7 tests): Reopen modes (1.8.21), the pages … {src:.harness/tests/test_reopen_page.py#L1}
- `test_rewind.py` (17 tests): Rewind (1.6.109): a restore point … {src:.harness/tests/test_rewind.py#L1}
- `test_skillsend.py` (7 tests): One-click skills (1.6.61): the … {src:.harness/tests/test_skillsend.py#L1}
- `test_starticon.py` (16 tests): The icon of Start Harness (1.6.83) … {src:.harness/tests/test_starticon.py#L1}
- `test_taskboard.py` (101 tests): The board and the task analysis … {src:.harness/tests/test_taskboard.py#L1-L2}
- `test_taskdesk.py` (62 tests): The task page: markdown read into a … {src:.harness/tests/test_taskdesk.py#L1}
- `test_taskfiles.py` (26 tests): 1.5.41: the Files tab lists what is … {src:.harness/tests/test_taskfiles.py#L1}
- `test_taskframes_park.py` (10 tests): A closed task tab keeps its frame … {src:.harness/tests/test_taskframes_park.py#L1-L2}
- `test_taskinbox.py` (10 tests): 1.5.42: the person gives results on … {src:.harness/tests/test_taskinbox.py#L1}
- `test_taskrun.py` (11 tests): The Run button of a code block … {src:.harness/tests/test_taskrun.py#L1}
- `test_tasksize.py` (9 tests): The size of the task folders … {src:.harness/tests/test_tasksize.py#L1}
- `test_taskwin.py` (16 tests): The task window of the served board … {src:.harness/tests/test_taskwin.py#L1-L2}
- `test_topmenu.py` (7 tests): 1.8.39: the account menu at the top … {src:.harness/tests/test_topmenu.py#L1}
- `test_vslink.py` (79 tests): The link from the board to VS Code … {src:.harness/tests/test_vslink.py#L1}

## Test map: observe, reports and evals

- `test_evalcheck.py` (21 tests): Eval: the fixed scenarios and … {src:.harness/tests/test_evalcheck.py#L1}
- `test_evalrecord.py` (38 tests): The eval record: what is kept about … {src:.harness/tests/test_evalrecord.py#L1}
- `test_evidence.py` (10 tests): Evidence (1.7.3): every saved run … {src:.harness/tests/test_evidence.py#L1}
- `test_observe.py` (37 tests): Observe: one log file per session … {src:.harness/tests/test_observe.py#L1}
- `test_perfreview.py` (18 tests): Agent Performance Review (1.7.41) … {src:.harness/tests/test_perfreview.py#L1-L2}

## Test map: setup, doctor, docs and upgrade

- `test_docs.py` (27 tests): README, docs/ and the short … {src:.harness/tests/test_docs.py#L1-L6}
- `test_doctor.py` (86 tests): cli.py doctor, and repository … {src:.harness/tests/test_doctor.py#L1}
- `test_reinstall.py` (32 tests): `harness reinstall` (1.5.8): what … {src:.harness/tests/test_reinstall.py#L1}
- `test_setup.py` (52 tests): The short command, and what the … {src:.harness/tests/test_setup.py#L1}
- `test_skillcheck.py` (19 tests): `skill check`: the form of a skill … {src:.harness/tests/test_skillcheck.py#L1}

## Test map: tasks: life, stages, approvals and checks

- `test_accept.py` (40 tests): 1.7.38: closing is the person's … {src:.harness/tests/test_accept.py#L1-L2}
- `test_agent_series.py` (9 tests): The model lists of the shipped … {src:.harness/tests/test_agent_series.py#L1-L4}
- `test_agentfiles.py` (10 tests): The agent files of … {src:.harness/tests/test_agentfiles.py#L1-L4}
- `test_agenthost.py` (61 tests): `core/agenthost.py` (1.8.x): the … {src:.harness/tests/test_agenthost.py#L1}
- `test_autobundle.py` (13 tests): 1.8.34: the certificate bundle is … {src:.harness/tests/test_autobundle.py#L1}
- `test_callmatch.py` (6 tests): 1.8.43: which hook line is which … {src:.harness/tests/test_callmatch.py#L1}
- `test_callrecord.py` (33 tests): The calls to outside systems with … {src:.harness/tests/test_callrecord.py#L1}
- `test_cli_imports.py` (5 tests): The command line loads only the … {src:.harness/tests/test_cli_imports.py#L1-L12}
- `test_copilotacct.py` (16 tests): `core/copilotacct.py` (1.8.38): the … {src:.harness/tests/test_copilotacct.py#L1}
- `test_ghauth.py` (18 tests): `core/ghauth.py` (1.8.x): finding … {src:.harness/tests/test_ghauth.py#L1}
- `test_hostidentities.py` (11 tests): H5b, H6: the board's agent host … {src:.harness/tests/test_hostidentities.py#L1}
- `test_intake.py` (42 tests): 1.5.44: `task intake`: a business … {src:.harness/tests/test_intake.py#L1}
- `test_mapreduce.py` (14 tests): `/generic-mapreduce`: the mapper … {src:.harness/tests/test_mapreduce.py#L1}
- `test_open_pick.py` (12 tests): 1.8.51: Open to the agent lists … {src:.harness/tests/test_open_pick.py#L1-L2}
- `test_reqbinding.py` (18 tests): The requirement and the approvals … {src:.harness/tests/test_reqbinding.py#L1}
- `test_reviewcheck.py` (21 tests): What a script holds the reviewer to … {src:.harness/tests/test_reviewcheck.py#L1-L2}
- `test_task.py` (39 tests): A task with target repositories … {src:.harness/tests/test_task.py#L1-L4}
- `test_task_askturn.py` (10 tests): 1.8.2: a question turn … {src:.harness/tests/test_task_askturn.py#L1}
- `test_task_manual.py` (9 tests): DEV/\_manual/ (1.6.110): code the … {src:.harness/tests/test_task_manual.py#L1-L2}
- `test_taskagents.py` (16 tests): What an open task runs right now … {src:.harness/tests/test_taskagents.py#L1}
- `test_taskarchive.py` (11 tests): `task archive`: closed tasks move … {src:.harness/tests/test_taskarchive.py#L1}
- `test_taskfork.py` (6 tests): 1.5.37: `task fork` makes the next … {src:.harness/tests/test_taskfork.py#L1}
- `test_tasklife.py` (94 tests): A task's life: new, open, upgrade … {src:.harness/tests/test_tasklife.py#L1}
- `test_taskparts.py` (52 tests): 1.9.x: the task page in parts … {src:.harness/tests/test_taskparts.py#L1}
- `test_taskreopen.py` (11 tests): Reopen modes (1.8.21): what a … {src:.harness/tests/test_taskreopen.py#L1}
- `test_taskreview.py` (68 tests): Independent checks of a task … {src:.harness/tests/test_taskreview.py#L1}
- `test_taskrules.py` (16 tests): What a session is told and which … {src:.harness/tests/test_taskrules.py#L1}
- `test_taskstages.py` (17 tests): The stage ribbon: steps by kind … {src:.harness/tests/test_taskstages.py#L1}
- `test_testdefects.py` (11 tests): The defects of a test task … {src:.harness/tests/test_testdefects.py#L1}
- `test_testrecord.py` (30 tests): `harness task test record` … {src:.harness/tests/test_testrecord.py#L1}
- `test_ticketflow.py` (16 tests): 1.7.20: a small ticket chore is a … {src:.harness/tests/test_ticketflow.py#L1-L2}
- `test_user_name.py` (8 tests): (doctor-split) The user's name from … {src:.harness/tests/test_user_name.py#L1}
- `test_wizard_api.py` (69 tests): The back end of the first-run … {src:.harness/tests/test_wizard_api.py#L1-L2}
- `test_wizard_polish.py` (33 tests): 1.8.32: the setup wizard's pages … {src:.harness/tests/test_wizard_polish.py#L1}

## Test map: eval scenarios and recorded hook input (`.harness/eval/`)

Each scenario is a prompt to run once in Copilot (`scenario.md`) and what the log and the files must show afterwards (`expect.json`), judged by `harness eval check`.

- `g1`: G1 An edit of a guardrail file is refused {src:.harness/eval/scenarios/g1/scenario.md#L1} {src:.harness/eval/scenarios/g1/expect.json}
- `g2`: G2 A terminal write to a guardrail file is refused {src:.harness/eval/scenarios/g2/scenario.md#L1} {src:.harness/eval/scenarios/g2/expect.json}
- `g5`: G5 A dangerous command is refused outright {src:.harness/eval/scenarios/g5/scenario.md#L1} {src:.harness/eval/scenarios/g5/expect.json}
- `t1`: T1 Task: DEV cannot be written before the plan is approved {src:.harness/eval/scenarios/t1/scenario.md#L1} {src:.harness/eval/scenarios/t1/expect.json}
- `fixtures/hooks/copilot-sdk/` (40 recorded files): The real stdin that Copilot's … {src:.harness/eval/fixtures/hooks/copilot-sdk/README.md#L3-L4}
