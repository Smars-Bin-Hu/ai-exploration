---
title: Version history
subject: Version history
layer: reference
file: 34 Version history
harness_tag: 731539ee
---

## Version history: what this file holds

The version history lists the versions of the harness from 1.0.0 (2026-10-04) to 1.9.0-beta (2026-11-30), newest first, from the release notes `docs/07-release-notes.md` at version 731539ee {src:docs/07-release-notes.md#L1-L9}. In 1.8.4 the release notes were compacted: they are one section for each minor version (10 sections), the heading of a section names its newest version and the versions it covers, and each entry carries the version that brought it in parentheses, like (1.8.58) {src:docs/07-release-notes.md#L33}. The notes name 170 versions in the tags of their entries or in a heading; the others of a section's range have no entry of their own and are listed under the section with its heading. Each version has the lead-in of each of its entries, grouped by Added, Fixed and Retired, each with the line of the full entry in the release notes; an entry tagged with several versions is listed under each of them. The notes give the dates of a section, not of a version. The section 1.9.0-beta is the build of 731539ee; its entries carry no tag or the tag (1.9). It answers "when did X come in" and "what changed in version Y". Why each version changed is in the file Version story.

## Version history: 1.9.0-beta (2026-11-30)

The section of the release notes for 1.9.0-beta starts at its heading {src:docs/07-release-notes.md#L11}; it names 1 version in its entries.

**1.9.0-beta**. Added: Hooks run in a Copilot extension {src:docs/07-release-notes.md#L15}; The board checks before it sends {src:docs/07-release-notes.md#L16}; The board stops a turn nobody judges {src:docs/07-release-notes.md#L17}; Doctor reports the extension {src:docs/07-release-notes.md#L18}; What the board does in a minute {src:docs/07-release-notes.md#L30}; The board looks at its files less {src:docs/07-release-notes.md#L31}; Commands start with less to load {src:docs/07-release-notes.md#L32}. Retired: Command hooks {src:docs/07-release-notes.md#L22}; Allow all in board chats {src:docs/07-release-notes.md#L23}; Known risk {src:docs/07-release-notes.md#L24}; A sign-out of Copilot can show later {src:docs/07-release-notes.md#L155}.

## Version history: 1.8.x (versions 1.8.0 to 1.8.61, 2026-11-17 to 2026-11-27)

The section of the release notes for 1.8.x starts at its heading {src:docs/07-release-notes.md#L26}; it names 59 versions in its entries.

**1.8.61**. Fixed: A read whose output goes into the task folder no longer waits for you after a `cd` {src:docs/07-release-notes.md#L93}; A read that sets a date first no longer waits for you {src:docs/07-release-notes.md#L94}.

**1.8.60**. Fixed: A task made from the board took long to appear {src:docs/07-release-notes.md#L95}.

**1.8.59**. Fixed: A pass that a later change undid was not explained {src:docs/07-release-notes.md#L96}.

**1.8.58**. Added: Faster hooks: the board judges them {src:docs/07-release-notes.md#L33}; Hooks start Python directly {src:docs/07-release-notes.md#L34}; The hook after a call runs only where it does something {src:docs/07-release-notes.md#L35}. Fixed: A write into the harness's runtime folder through a variable {src:docs/07-release-notes.md#L97}; Some commands took the gate minutes {src:docs/07-release-notes.md#L98}.

**1.8.56**. Added: Acknowledge a hook that timed out {src:docs/07-release-notes.md#L36}. Fixed: The gate did not run on VS Code 1.148 {src:docs/07-release-notes.md#L99}; The board on a slow computer {src:docs/07-release-notes.md#L100}; Less background work from an open board page {src:docs/07-release-notes.md#L101}.

**1.8.55**. Fixed: An approval reached the agent only when it waited {src:docs/07-release-notes.md#L102}.

**1.8.54**. Added: The results of calls to outside systems, on the task page {src:docs/07-release-notes.md#L37}.

**1.8.53**. Added: Open to the agent: pick the connections {src:docs/07-release-notes.md#L38}. Fixed: The open mark in the list cut off "open" {src:docs/07-release-notes.md#L103}. Retired: An opened connection passes only its write list {src:docs/07-release-notes.md#L156}.

**1.8.52**. Fixed: A slow record hook no longer says the agent cannot work {src:docs/07-release-notes.md#L104}.

**1.8.51**. Fixed: `harness as` with a Windows account failed on a long command {src:docs/07-release-notes.md#L105}.

**1.8.50**. Fixed: Reopen and hand to the agent showed nothing until the agent had opened the task {src:docs/07-release-notes.md#L106}.

**1.8.49**. Fixed: "Waits for you" while the agent was still writing {src:docs/07-release-notes.md#L107}; A plan beside an open requirement {src:docs/07-release-notes.md#L108}. Retired: One code for the requirement and the plan {src:docs/07-release-notes.md#L157}.

**1.8.48**. Fixed: A call could run without the gate on a slow computer {src:docs/07-release-notes.md#L109}.

**1.8.47**. Fixed: The super agent's line of a task that delivered again could show the task's previous reply, not the new one {src:docs/07-release-notes.md#L110}; Waiting for you {src:docs/07-release-notes.md#L111}.

**1.8.46**. Fixed: The button of the Enter screen could show no words until a reload {src:docs/07-release-notes.md#L113}.

**1.8.45**. Fixed: On a slow computer, the Agent actions tab showed a terminal call with no command and could not open most calls, and a round opened from \*\*Earlier rounds\*\* showed only the agent's words {src:docs/07-release-notes.md#L112}.

**1.8.44**. Fixed: The button of the Enter screen could show no words until a reload {src:docs/07-release-notes.md#L113}.

**1.8.43**. Added: What a task said goes into its thread in the super agent chat {src:docs/07-release-notes.md#L39}. Fixed: The super agent's card of a stopped task showed the agent's notes from the middle of its turn ("I'll run it again…", "Now update LOG.md…") with its reply {src:docs/07-release-notes.md#L114}. Retired: The reply box on the super agent's card of a stopped task {src:docs/07-release-notes.md#L158}.

**1.8.42**. Added: A connection of your own on PROD {src:docs/07-release-notes.md#L40}.

**1.8.41**. Fixed: `Code` in the agent's replies and in the task's documents did not stand out from the words around it {src:docs/07-release-notes.md#L115}; A section of Settings you switched to could stay as grey bars {src:docs/07-release-notes.md#L116}.

**1.8.40**. Added: The super agent can do what a task page does {src:docs/07-release-notes.md#L41}; The super agent knows why a task stopped {src:docs/07-release-notes.md#L42}. Fixed: The Closed list of the super agent showed at most 12 tasks while its button counted them all {src:docs/07-release-notes.md#L117}.

**1.8.39**. Added: An account menu at the top right {src:docs/07-release-notes.md#L43}. Retired: The Settings gear, the Appearance sliders, the house and the stop button {src:docs/07-release-notes.md#L159}.

**1.8.38**. Added: Your Copilot credits in Settings {src:docs/07-release-notes.md#L44}.

**1.8.37**. Fixed: The setup guide stopped at sync when the knowledge base brings its own skills {src:docs/07-release-notes.md#L118}.

**1.8.36**. Added: Tasks open next to the board {src:docs/07-release-notes.md#L45}.

**1.8.35**. Added: The Copilot page in Settings says how Copilot is {src:docs/07-release-notes.md#L49}.

**1.8.34**. Added: Motion in the first run {src:docs/07-release-notes.md#L46}; The programs' own icons {src:docs/07-release-notes.md#L47}; The certificate bundle made by itself {src:docs/07-release-notes.md#L48}; The GitHub account in Settings {src:docs/07-release-notes.md#L50}. Fixed: After Confirm the Enter screen showed a grey \*Checking…\* for seconds while doctor ran again {src:docs/07-release-notes.md#L119}; The 3D robot's feet stood in the letters of the Enter screen's wordmark {src:docs/07-release-notes.md#L120}. Retired: Network and the third group of Settings {src:docs/07-release-notes.md#L160}; Skill prefix in Settings {src:docs/07-release-notes.md#L161}; VS Code as a required line of the Enter screen {src:docs/07-release-notes.md#L162}.

**1.8.33**. Added: Walk the setup guide again {src:docs/07-release-notes.md#L52}.

**1.8.32**. Added: A tool pack can be a sample {src:docs/07-release-notes.md#L54}. Fixed: The first-run screens, after two walkthroughs by a newcomer {src:docs/07-release-notes.md#L122}; After a language switch the Enter screen stayed nearly empty for seconds on a slow computer {src:docs/07-release-notes.md#L123}; A 40 or 64 digit hex digest (a certificate thumbprint, a commit) was masked as a key in the board's chat {src:docs/07-release-notes.md#L124}. Retired: Try the sample {src:docs/07-release-notes.md#L164}; Language and Restart board in the sliders panel {src:docs/07-release-notes.md#L165}.

**1.8.31**. Fixed: A task you had talked to after its delivery never asked to be accepted again {src:docs/07-release-notes.md#L125}; Approve and Dismiss on a held call were refused with "the agent is at work" between the hold and the agent's wait, and after a wait ran out {src:docs/07-release-notes.md#L126}.

**1.8.30**. Added: A setup wizard for a new copy {src:docs/07-release-notes.md#L56}; An Enter screen with one button {src:docs/07-release-notes.md#L57}; A dot on the gear {src:docs/07-release-notes.md#L58}; Settings {src:docs/07-release-notes.md#L59}; Send to the folder in Settings {src:docs/07-release-notes.md#L60}. Fixed: A board ended by the system (SIGTERM on macOS, the console window closed or Ctrl+Break on Windows) left its agent host running {src:docs/07-release-notes.md#L127}. Retired: The Get ready form {src:docs/07-release-notes.md#L166}; The lists of the Enter screen {src:docs/07-release-notes.md#L167}; The board's yellow block {src:docs/07-release-notes.md#L168}; The Tool packs, Connections & sign-ins and Local windows as separate windows {src:docs/07-release-notes.md#L169}.

**1.8.29**. Fixed: A password saved again for a connection reached the agent host only after a restart of the computer, and a board restart kept the old host {src:docs/07-release-notes.md#L128}; The agent host kept running after the board was stopped, and a reinstall could find files of the old copy held {src:docs/07-release-notes.md#L129}.

**1.8.28**. Added: The board's own agent host {src:docs/07-release-notes.md#L61}; Identities without ticking {src:docs/07-release-notes.md#L62}. Retired: Open, Restart and Open with identities of VS Code {src:docs/07-release-notes.md#L170}.

**1.8.27**. Added: Tools for a long round in the board's chat {src:docs/07-release-notes.md#L88}.

**1.8.26**. Added: The board's chat shows the whole round {src:docs/07-release-notes.md#L86}; A card for each thing the chat waits for {src:docs/07-release-notes.md#L87}.

**1.8.25**. Added: The super agent command deck {src:docs/07-release-notes.md#L80}; The pop-out is a plain chat {src:docs/07-release-notes.md#L81}. Fixed: A slow approval covered the whole page until the server answered {src:docs/07-release-notes.md#L130}; At most window widths the search and greeting pills at the top right covered the mode tabs, \*+ New task\* and the task page's tools {src:docs/07-release-notes.md#L131}; Off work {src:docs/07-release-notes.md#L132}; View {src:docs/07-release-notes.md#L133}; On a slow work computer a task page took 10–20 seconds to open, and the board read files without pause {src:docs/07-release-notes.md#L134}.

**1.8.24**. Added: Where the time of the agents goes: `harness speed` {src:docs/07-release-notes.md#L89}.

**1.8.23**. Fixed: After an update of the folder while the board ran in the background {src:docs/07-release-notes.md#L151}.

**1.8.22**. Added: The command of each call on the Agent actions tab {src:docs/07-release-notes.md#L79}.

**1.8.21**. Added: Reopen a closed task from its page or the List, said before you press {src:docs/07-release-notes.md#L78}.

**1.8.19**. Added: The top right in one row, and a calmer stop {src:docs/07-release-notes.md#L85}.

**1.8.18**. Added: Checks of a closed task {src:docs/07-release-notes.md#L84}. Fixed: Opening a closed task again failed on Windows with `WinError 5` when something had a file under `DEV/` open {src:docs/07-release-notes.md#L150}.

**1.8.17**. Added: Open a closed task again from the super view {src:docs/07-release-notes.md#L77}.

**1.8.16**. Added: Green stamps on the Requirement, Changes and Scripts tabs {src:docs/07-release-notes.md#L83}.

**1.8.15**. Fixed: On a slow work computer fixed time limits made slowness look like a failure {src:docs/07-release-notes.md#L135}.

**1.8.14**. Added: Message a task directly from the super view {src:docs/07-release-notes.md#L76}. Retired: Asking a task read-only from the super view's input {src:docs/07-release-notes.md#L175}.

**1.8.13**. Fixed: On a slow work computer the Enter screen turned Enter off with every line green, saying the board did not answer {src:docs/07-release-notes.md#L147}; `harness doctor` often ran out of its 300 seconds on a work computer {src:docs/07-release-notes.md#L148}; VS Code had been open for minutes and the Enter screen still said to open it {src:docs/07-release-notes.md#L149}.

**1.8.11**. Added: The board in the background {src:docs/07-release-notes.md#L75}; Pairing you do not see {src:docs/07-release-notes.md#L82}. Fixed: A pairing link stopped working as soon as a newer one was made, and the page only said the code was wrong {src:docs/07-release-notes.md#L146}.

**1.8.10**. Added: Trying a change in an environment before the plan {src:docs/07-release-notes.md#L73}.

**1.8.9**. Added: The Scripts tab {src:docs/07-release-notes.md#L71}; A map of the task folder {src:docs/07-release-notes.md#L72}. Fixed: A task folder grew to hundreds of files {src:docs/07-release-notes.md#L145}. Retired: `DEV/_manual/` {src:docs/07-release-notes.md#L173}; Deploys to IST by the agent {src:docs/07-release-notes.md#L174}.

**1.8.8**. Fixed: With VS Code open but not ready for the board yet (on a work computer it takes about a minute after the window opens), the Enter screen said VS Code was not open, with a button to restart it, and saw … {src:docs/07-release-notes.md#L143}.

**1.8.7**. Added: Your actions never wait behind the board's reading {src:docs/07-release-notes.md#L70}. Fixed: On a slow computer with many tasks, a message was often refused as "not taken in time", and a New task VS Code answered late left an empty chat {src:docs/07-release-notes.md#L142}.

**1.8.6**. Fixed: When VS Code refused or did not answer (New task, a message, Try again), the board said only "AhpError": it now says whether VS Code was too slow, Copilot was not ready, or what VS Code answered; a … {src:docs/07-release-notes.md#L141}.

**1.8.5**. Added: Starting, being created, a turning button {src:docs/07-release-notes.md#L68}; A display name for a task {src:docs/07-release-notes.md#L69}. Fixed: A chat whose last turn failed looked like a task at work or one waiting for you: it is the state \*error\* now, with the error's words on the task page, a red item in Live, and Try again {src:docs/07-release-notes.md#L139}; After an answer, an approval or Try again, the page kept the old card and its buttons until the agent was seen to work, and Try again gave no sign it was pressed {src:docs/07-release-notes.md#L140}.

**1.8.4**. Added: The super view as a place to finish things {src:docs/07-release-notes.md#L65}; Your own words in Go on in a new chat {src:docs/07-release-notes.md#L67}. Retired: Accept and close at once {src:docs/07-release-notes.md#L172}.

**1.8.3**. Added: The super agent view {src:docs/07-release-notes.md#L64}; Say something while an agent waits on its question {src:docs/07-release-notes.md#L66}.

**1.8.2**. Fixed: The Agent Performance Review button made the agent stop and ask you to type the skill {src:docs/07-release-notes.md#L137}.

**1.8.1**. Fixed: On a slow work computer, calls of one session waited out and were refused, and two of them could write the same task file {src:docs/07-release-notes.md#L136}.

**1.8.0**. Added: A new autorun {src:docs/07-release-notes.md#L63}. Fixed: The gate let the agent run `harness task allow --conn`, `--links` or `--off` {src:docs/07-release-notes.md#L138}. Retired: The old autorun {src:docs/07-release-notes.md#L171}.

Versions of the 1.8.x range that no entry names, and that the compacted notes therefore describe only through their section {src:docs/07-release-notes.md#L26}: **1.8.57**, **1.8.20**, **1.8.12**.

## Version history: 1.7.x (versions 1.7.0 to 1.7.46, 2026-11-04 to 2026-11-16)

The section of the release notes for 1.7.x starts at its heading {src:docs/07-release-notes.md#L177}; it names 33 versions in its entries.

**1.7.46**. Added: The light theme on the Enter screen over a wallpaper {src:docs/07-release-notes.md#L200}.

**1.7.45**. Added: A busy work computer {src:docs/07-release-notes.md#L198}.

**1.7.44**. Added: More SQL Server reads pass {src:docs/07-release-notes.md#L199}.

**1.7.43**. Fixed: `harness task link add ado:<id>` was refused by the gate {src:docs/07-release-notes.md#L214}.

**1.7.42**. Added: `task fetch --read` {src:docs/07-release-notes.md#L196}; Open VS Code with identities the first time {src:docs/07-release-notes.md#L197}. Fixed: A dry run, its approval and the promote started hundreds of git processes on a work computer; promote refused a write-back for copies only read {src:docs/07-release-notes.md#L215}.

**1.7.41**. Added: Agent Performance Review {src:docs/07-release-notes.md#L195}. Fixed: Restart VS Code on Windows said "did not quit" when no VS Code was open {src:docs/07-release-notes.md#L212}. Retired: Credits rule {src:docs/07-release-notes.md#L238}.

**1.7.40**. Fixed: Open VS Code with a Windows account failed with `CreateProcessWithLogonW failed`, and the `az login` window could open behind the browser {src:docs/07-release-notes.md#L205}.

**1.7.39**. Fixed: The harness did not start on Python 3.9 to 3.11, because of one line that only 3.12 read {src:docs/07-release-notes.md#L204}.

**1.7.38**. Added: Open to the agent {src:docs/07-release-notes.md#L183}; A stricter gate {src:docs/07-release-notes.md#L191}; Enter screen and board setup {src:docs/07-release-notes.md#L192}; Folder update as a git pull {src:docs/07-release-notes.md#L193}; Task Record and report {src:docs/07-release-notes.md#L194}. Fixed: A shell behind `harness as` or an unknown program was not judged, and a fault in the hook's task part stopped the whole session {src:docs/07-release-notes.md#L206}; A held call could be dropped from the list after 50 others, and calls of no open task were not shown {src:docs/07-release-notes.md#L207}; The ⋯ menu of a task page could not be reached on narrow windows, so Close was out of reach {src:docs/07-release-notes.md#L208}; A connection that passed its test turned to "does not answer" minutes later {src:docs/07-release-notes.md#L209}. Retired: The old confirmation code of eight characters {src:docs/07-release-notes.md#L219}; The agent closing a look or ticket chore {src:docs/07-release-notes.md#L220}; The second click "tell the agent to go on" {src:docs/07-release-notes.md#L221}; Open to the agent by environment {src:docs/07-release-notes.md#L222}; The Tools window with two tabs {src:docs/07-release-notes.md#L223}; Open VS Code with identities, and the Check and "Open VS Code with my identities" buttons {src:docs/07-release-notes.md#L224}; The old setup bar of the board and the Outside systems row {src:docs/07-release-notes.md#L225}; A program with no connection {src:docs/07-release-notes.md#L229}; A broken `gate.json` or tool pack file {src:docs/07-release-notes.md#L230}; The `UPDATE`/`DELETE` check {src:docs/07-release-notes.md#L231}; Dismiss {src:docs/07-release-notes.md#L239}; Other ways to a SQL Server {src:docs/07-release-notes.md#L240}; `harness as <connection>` with no server {src:docs/07-release-notes.md#L241}; Upgrading to 1.7.38 {src:docs/07-release-notes.md#L242}.

**1.7.37**. Added: This computer in Get ready {src:docs/07-release-notes.md#L189}. Retired: Tool folders {src:docs/07-release-notes.md#L226}; Get ready's company recipe row {src:docs/07-release-notes.md#L236}.

**1.7.33**. Retired: A company pack named like a factory pack {src:docs/07-release-notes.md#L237}.

**1.7.32**. Added: Company tab and skill names {src:docs/07-release-notes.md#L190}.

**1.7.30**. Added: Company tab and skill names {src:docs/07-release-notes.md#L190}. Retired: Installed tool packs {src:docs/07-release-notes.md#L227}.

**1.7.25**. Added: A stricter gate {src:docs/07-release-notes.md#L191}.

**1.7.23**. Fixed: The gate let a tool's program through behind `python3`, `bash` or a pipe, and held `ado --help 2>&1` wrongly {src:docs/07-release-notes.md#L210}; Held cards showed the wrong file, the wrong time zone or lost the code when View opened {src:docs/07-release-notes.md#L211}.

**1.7.22**. Fixed: Held cards showed the wrong file, the wrong time zone or lost the code when View opened {src:docs/07-release-notes.md#L211}.

**1.7.21**. Added: A stricter gate {src:docs/07-release-notes.md#L191}. Fixed: Held cards showed the wrong file, the wrong time zone or lost the code when View opened {src:docs/07-release-notes.md#L211}.

**1.7.20**. Retired: Servers {src:docs/07-release-notes.md#L228}.

**1.7.18**. Fixed: Make of the CA bundle on Windows read no chain {src:docs/07-release-notes.md#L213}.

**1.7.17**. Added: Connections and identities {src:docs/07-release-notes.md#L187}. Retired: Servers {src:docs/07-release-notes.md#L228}; Agent MCP use {src:docs/07-release-notes.md#L233}.

**1.7.15**. Added: Linked tickets {src:docs/07-release-notes.md#L188}.

**1.7.14**. Retired: Board pairing in VS Code's browser {src:docs/07-release-notes.md#L234}.

**1.7.13**. Retired: Writes held by default {src:docs/07-release-notes.md#L232}.

**1.7.12**. Added: Tool packs {src:docs/07-release-notes.md#L186}.

**1.7.11**. Added: This computer in Get ready {src:docs/07-release-notes.md#L189}.

**1.7.10**. Added: Evidence from environments {src:docs/07-release-notes.md#L184}; Connections and identities {src:docs/07-release-notes.md#L187}.

**1.7.9**. Retired: Run by hand {src:docs/07-release-notes.md#L235}.

**1.7.7**. Added: Held-call cards {src:docs/07-release-notes.md#L182}.

**1.7.6**. Added: Open to the agent {src:docs/07-release-notes.md#L183}.

**1.7.5**. Added: `harness wait` {src:docs/07-release-notes.md#L185}.

**1.7.4**. Added: Open to the agent {src:docs/07-release-notes.md#L183}.

**1.7.3**. Added: Evidence from environments {src:docs/07-release-notes.md#L184}. Retired: Writes held by default {src:docs/07-release-notes.md#L232}.

**1.7.0**. Added: Outside systems and the outbox {src:docs/07-release-notes.md#L181}.

Versions of the 1.7.x range that no entry names, and that the compacted notes therefore describe only through their section {src:docs/07-release-notes.md#L177}: **1.7.36**, **1.7.35**, **1.7.34**, **1.7.31**, **1.7.29**, **1.7.28**, **1.7.27**, **1.7.26**, **1.7.24**, **1.7.19**, **1.7.16**, **1.7.8**, **1.7.2**, **1.7.1**.

## Version history: 1.6.x (versions 1.6.0 to 1.6.113, 2026-10-31 to 2026-11-05)

The section of the release notes for 1.6.x starts at its heading {src:docs/07-release-notes.md#L244}; it names 25 versions in its entries.

**1.6.113**. Fixed: Time and usage counted a prompt wholly in its last stage; each stage it ran through is now counted, and a `/compact` has its own line {src:docs/07-release-notes.md#L276}.

**1.6.112**. Fixed: A notice window froze the page's refresh; a text box lost its caret and place on redraw {src:docs/07-release-notes.md#L275}.

**1.6.111**. Fixed: The board stayed on the old chat after you moved a task to a new chat in VS Code, and a send could go to the chat you left {src:docs/07-release-notes.md#L273}.

**1.6.110**. Added: Code you run by hand {src:docs/07-release-notes.md#L262}. Retired: Task folder root {src:docs/07-release-notes.md#L296}.

**1.6.109**. Added: Rewind {src:docs/07-release-notes.md#L260}; Knowledge base map for hidden uses {src:docs/07-release-notes.md#L263}; Archive prompt {src:docs/07-release-notes.md#L264}; Panel and context tools {src:docs/07-release-notes.md#L266}. Fixed: Board loading took up to 15 seconds with many tasks and logs; it now opens in under half a second {src:docs/07-release-notes.md#L271}; Coming from an older copy failed on paths deeper than 260 characters on Windows and gave no sign of progress {src:docs/07-release-notes.md#L272}; Time and usage counted a prompt wholly in its last stage; each stage it ran through is now counted, and a `/compact` has its own line {src:docs/07-release-notes.md#L276}. Retired: A slash command no longer switches checks on {src:docs/07-release-notes.md#L292}.

**1.6.107**. Fixed: A notice window froze the page's refresh; a text box lost its caret and place on redraw {src:docs/07-release-notes.md#L275}.

**1.6.106**. Retired: Tab groups renamed {src:docs/07-release-notes.md#L290}.

**1.6.105**. Fixed: The board kept saying the agent worked while VS Code said the chat waited for you, greying buttons for up to 30 minutes {src:docs/07-release-notes.md#L274}.

**1.6.103**. Added: Panel and context tools {src:docs/07-release-notes.md#L266}.

**1.6.102**. Fixed: Long code names were masked as `***` on the board; they now show {src:docs/07-release-notes.md#L277}.

**1.6.101**. Retired: Chats no longer start on Copilot Fusion by themselves {src:docs/07-release-notes.md#L295}.

**1.6.100**. Added: Task files editable on the board {src:docs/07-release-notes.md#L258}.

**1.6.99**. Added: Queue, Try again, Withdraw {src:docs/07-release-notes.md#L259}.

**1.6.98**. Added: Per-round and subagent info on Live {src:docs/07-release-notes.md#L261}.

**1.6.95**. Added: Pack for colleagues {src:docs/07-release-notes.md#L265}.

**1.6.94**. Retired: Tab groups renamed {src:docs/07-release-notes.md#L290}; Board no longer asks you to run commands {src:docs/07-release-notes.md#L300}; Terminal window runs any command {src:docs/07-release-notes.md#L301}.

**1.6.92**. Added: Terminal window {src:docs/07-release-notes.md#L255}. Retired: Code standards {src:docs/07-release-notes.md#L298}; Board no longer asks you to run commands {src:docs/07-release-notes.md#L300}.

**1.6.91**. Added: Copilot Fusion {src:docs/07-release-notes.md#L254}.

**1.6.89**. Added: Company knowledge base checks {src:docs/07-release-notes.md#L256}. Retired: `harness company sync` run by hand removes too {src:docs/07-release-notes.md#L299}.

**1.6.88**. Retired: Close with open steps {src:docs/07-release-notes.md#L294}.

**1.6.87**. Added: Go on in a new chat {src:docs/07-release-notes.md#L257}.

**1.6.59**. Retired: Skill `harness-rookie-get-me-ready` {src:docs/07-release-notes.md#L281}.

**1.6.46**. Retired: `depends_on` {src:docs/07-release-notes.md#L284}.

**1.6.38**. Retired: `default` and `assisted` permissions in New task {src:docs/07-release-notes.md#L282}.

**1.6.0**. Added: Task board linked to VS Code {src:docs/07-release-notes.md#L248}; New task from the board {src:docs/07-release-notes.md#L249}; Start Harness {src:docs/07-release-notes.md#L250}; Enter screen and Get ready {src:docs/07-release-notes.md#L251}; How can I help? and Everything you can ask for {src:docs/07-release-notes.md#L252}; Knowledge base window {src:docs/07-release-notes.md#L253}; Task analysis and look {src:docs/07-release-notes.md#L267}. Retired: Plan and Autopilot on the board {src:docs/07-release-notes.md#L283}; Kind, tier and updated columns of the board list {src:docs/07-release-notes.md#L285}; Chat bar, old stage ribbon, answer and steer dialogs {src:docs/07-release-notes.md#L286}; The harness needs VS Code {src:docs/07-release-notes.md#L287}; Pairing {src:docs/07-release-notes.md#L288}; Names {src:docs/07-release-notes.md#L289}; Independent checks {src:docs/07-release-notes.md#L291}; The agent no longer closes a task that waits for your commit {src:docs/07-release-notes.md#L293}; `harness kb check` fails on a domain folder with an invalid name {src:docs/07-release-notes.md#L297}; Context warnings {src:docs/07-release-notes.md#L302}; Windows {src:docs/07-release-notes.md#L303}.

Versions of the 1.6.x range that no entry names, and that the compacted notes therefore describe only through their section {src:docs/07-release-notes.md#L244}: **1.6.108**, **1.6.104**, **1.6.97**, **1.6.96**, **1.6.93**, **1.6.90**, **1.6.86**, **1.6.85**, **1.6.84**, **1.6.83**, **1.6.82**, **1.6.81**, **1.6.80**, **1.6.79**, **1.6.78**, **1.6.77**, **1.6.76**, **1.6.75**, **1.6.74**, **1.6.73**, **1.6.72**, **1.6.71**, **1.6.70**, **1.6.69**, **1.6.68**, **1.6.67**, **1.6.66**, **1.6.65**, **1.6.64**, **1.6.63**, **1.6.62**, **1.6.61**, **1.6.60**, **1.6.58**, **1.6.57**, **1.6.56**, **1.6.55**, **1.6.54**, **1.6.53**, **1.6.52**, **1.6.51**, **1.6.50**, **1.6.49**, **1.6.48**, **1.6.47**, **1.6.45**, **1.6.44**, **1.6.43**, **1.6.42**, **1.6.41**, **1.6.40**, **1.6.39**, **1.6.37**, **1.6.36**, **1.6.35**, **1.6.34**, **1.6.33**, **1.6.32**, **1.6.31**, **1.6.30**, **1.6.29**, **1.6.28**, **1.6.27**, **1.6.26**, **1.6.25**, **1.6.24**, **1.6.23**, **1.6.22**, **1.6.21**, **1.6.20**, **1.6.19**, **1.6.18**, **1.6.17**, **1.6.16**, **1.6.15**, **1.6.14**, **1.6.13**, **1.6.12**, **1.6.11**, **1.6.10**, **1.6.9**, **1.6.8**, **1.6.7**, **1.6.6**, **1.6.5**, **1.6.4**, **1.6.3**, **1.6.2**, **1.6.1**.

## Version history: 1.5.x (versions 1.5.0 to 1.5.62, 2026-10-18 to 2026-10-31)

The section of the release notes for 1.5.x starts at its heading {src:docs/07-release-notes.md#L305}; it names 28 versions in its entries.

**1.5.61**. Fixed: The gate now reads a GPT `apply_patch` that arrives as plain text, so guardrail and task rules apply to it {src:docs/07-release-notes.md#L328}. Retired: Write tools {src:docs/07-release-notes.md#L344}.

**1.5.60**. Added: Company content {src:docs/07-release-notes.md#L321}. Retired: Code standards {src:docs/07-release-notes.md#L346}.

**1.5.57**. Added: Rounds {src:docs/07-release-notes.md#L314}.

**1.5.54**. Added: Task report {src:docs/07-release-notes.md#L322}.

**1.5.53**. Retired: `harness.cmd` on Windows {src:docs/07-release-notes.md#L340}.

**1.5.52**. Retired: Compare file picker {src:docs/07-release-notes.md#L343}.

**1.5.49**. Added: Changes tab compare {src:docs/07-release-notes.md#L313}.

**1.5.46**. Retired: `tools.override.json` {src:docs/07-release-notes.md#L345}.

**1.5.44**. Added: Intake {src:docs/07-release-notes.md#L315}.

**1.5.42**. Added: Give results on the page {src:docs/07-release-notes.md#L316}.

**1.5.37**. Added: `harness task fork <new> --from <old> --kind <kind>` {src:docs/07-release-notes.md#L319}.

**1.5.34**. Fixed: The VS Code hook rules are re-added when VS Code drops them from a prompt {src:docs/07-release-notes.md#L329}. Retired: Commit tab {src:docs/07-release-notes.md#L335}.

**1.5.32**. Retired: The admin agent {src:docs/07-release-notes.md#L334}.

**1.5.31**. Added: `harness task handoff run --env DEV --what "..."` {src:docs/07-release-notes.md#L318}.

**1.5.30**. Retired: Plan approval {src:docs/07-release-notes.md#L337}.

**1.5.29**. Retired: `task close` {src:docs/07-release-notes.md#L341}.

**1.5.28**. Retired: Test results {src:docs/07-release-notes.md#L342}.

**1.5.22**. Retired: Buttons while the agent works {src:docs/07-release-notes.md#L338}.

**1.5.20**. Retired: Buttons while the agent works {src:docs/07-release-notes.md#L338}.

**1.5.16**. Added: Task states {src:docs/07-release-notes.md#L311}. Retired: "Not waiting for you" and "Running" {src:docs/07-release-notes.md#L339}.

**1.5.15**. Added: Lobby board {src:docs/07-release-notes.md#L310}.

**1.5.14**. Added: Task page stages and tabs {src:docs/07-release-notes.md#L312}.

**1.5.12**. Retired: Task names {src:docs/07-release-notes.md#L336}.

**1.5.11**. Added: Test flow {src:docs/07-release-notes.md#L317}.

**1.5.8**. Added: `harness reinstall --from <old copy>` {src:docs/07-release-notes.md#L320}.

**1.5.5**. Fixed: A prompt cancelled in VS Code now shows as waiting for you {src:docs/07-release-notes.md#L327}.

**1.5.3**. Added: `[ZH]` / `[EN]` in a prompt {src:docs/07-release-notes.md#L323}.

**1.5.0**. Added: Knowledge base wizard {src:docs/07-release-notes.md#L309}. Retired: Old beginner skill names {src:docs/07-release-notes.md#L333}.

Versions of the 1.5.x range that no entry names, and that the compacted notes therefore describe only through their section {src:docs/07-release-notes.md#L305}: **1.5.62**, **1.5.59**, **1.5.58**, **1.5.56**, **1.5.55**, **1.5.51**, **1.5.50**, **1.5.48**, **1.5.47**, **1.5.45**, **1.5.43**, **1.5.41**, **1.5.40**, **1.5.39**, **1.5.38**, **1.5.36**, **1.5.35**, **1.5.33**, **1.5.27**, **1.5.26**, **1.5.25**, **1.5.24**, **1.5.23**, **1.5.21**, **1.5.19**, **1.5.18**, **1.5.17**, **1.5.13**, **1.5.10**, **1.5.9**, **1.5.7**, **1.5.6**, **1.5.4**, **1.5.2**, **1.5.1**.

## Version history: 1.4.x (versions 1.4.0 to 1.4.40, 2026-10-13 to 2026-10-18)

The section of the release notes for 1.4.x starts at its heading {src:docs/07-release-notes.md#L348}; it names 17 versions in its entries.

**1.4.35**. Fixed: The browser the board opens pairs reliably on Windows {src:docs/07-release-notes.md#L362}.

**1.4.33**. Retired: Closing {src:docs/07-release-notes.md#L378}.

**1.4.30**. Retired: Approval versions {src:docs/07-release-notes.md#L375}.

**1.4.28**. Retired: Quick-start reference files {src:docs/07-release-notes.md#L377}.

**1.4.23**. Retired: `task board` {src:docs/07-release-notes.md#L371}.

**1.4.22**. Retired: Markdown preview setting {src:docs/07-release-notes.md#L372}.

**1.4.19**. Added: Served board and task pages {src:docs/07-release-notes.md#L353}. Retired: `task board` {src:docs/07-release-notes.md#L371}; Markdown preview setting {src:docs/07-release-notes.md#L372}.

**1.4.17**. Retired: `/generic-skill-repair` {src:docs/07-release-notes.md#L376}.

**1.4.13**. Retired: `kb map --profile` and `.harness/profiles/` {src:docs/07-release-notes.md#L373}.

**1.4.11**. Added: Repository map {src:docs/07-release-notes.md#L356}.

**1.4.8**. Added: Knowledge base standard {src:docs/07-release-notes.md#L355}.

**1.4.6**. Added: Domain skills in the knowledge base {src:docs/07-release-notes.md#L357}. Retired: Domain skills {src:docs/07-release-notes.md#L374}.

**1.4.5**. Added: `harness task archive` {src:docs/07-release-notes.md#L354}.

**1.4.4**. Added: Served board and task pages {src:docs/07-release-notes.md#L353}.

**1.4.2**. Retired: Command output {src:docs/07-release-notes.md#L370}.

**1.4.1**. Added: More skills {src:docs/07-release-notes.md#L358}.

**1.4.0**. Added: Language setting {src:docs/07-release-notes.md#L352}. Fixed: Time between sessions and a still-going wait are counted as waiting {src:docs/07-release-notes.md#L363}. Retired: Default language {src:docs/07-release-notes.md#L367}; Setup skill rename {src:docs/07-release-notes.md#L368}; Task templates {src:docs/07-release-notes.md#L369}.

Versions of the 1.4.x range that no entry names, and that the compacted notes therefore describe only through their section {src:docs/07-release-notes.md#L348}: **1.4.40**, **1.4.39**, **1.4.38**, **1.4.37**, **1.4.36**, **1.4.34**, **1.4.32**, **1.4.31**, **1.4.29**, **1.4.27**, **1.4.26**, **1.4.25**, **1.4.24**, **1.4.21**, **1.4.20**, **1.4.18**, **1.4.16**, **1.4.15**, **1.4.14**, **1.4.12**, **1.4.10**, **1.4.9**, **1.4.7**, **1.4.3**.

## Version history: 1.3.x (versions 1.3.0 to 1.3.1, 2026-10-12)

The section of the release notes for 1.3.x starts at its heading {src:docs/07-release-notes.md#L380}; it names 2 versions in its entries.

**1.3.1**. Fixed: Chinese CLI text no longer shows as `\uXXXX` on a Windows pipe {src:docs/07-release-notes.md#L389}; `Push-Location` into a folder before a protected write is stopped by the gate {src:docs/07-release-notes.md#L390}. Retired: `docs/07-prompts.md` {src:docs/07-release-notes.md#L394}; Task reports {src:docs/07-release-notes.md#L395}; `output.encoding: auto` {src:docs/07-release-notes.md#L396}.

**1.3.0**. Added: Knowledge base write-back {src:docs/07-release-notes.md#L384}; `/generic-mapreduce` {src:docs/07-release-notes.md#L385}. Retired: Times {src:docs/07-release-notes.md#L397}.

## Version history: 1.2.x (version 1.2.0, 2026-10-11)

The section of the release notes for 1.2.x starts at its heading {src:docs/07-release-notes.md#L399}; it names 1 version in its entries.

**1.2.0**. Added: Task analysis page {src:docs/07-release-notes.md#L403}; Task board {src:docs/07-release-notes.md#L404}.

## Version history: 1.1.x (version 1.1.0, 2026-10-11)

The section of the release notes for 1.1.x starts at its heading {src:docs/07-release-notes.md#L406}; it names 1 version in its entries.

**1.1.0**. Added: Tasks {src:docs/07-release-notes.md#L410}; Independent checks {src:docs/07-release-notes.md#L411}. Retired: Task Levels {src:docs/07-release-notes.md#L415}; `verifier` agent and `[verify]` {src:docs/07-release-notes.md#L416}; `task start` {src:docs/07-release-notes.md#L417}; `orchestration.json` {src:docs/07-release-notes.md#L418}; `harness stats` {src:docs/07-release-notes.md#L419}.

## Version history: 1.0.x (versions 1.0.0 to 1.0.3, 2026-10-04 to 2026-10-10)

The section of the release notes for 1.0.x starts at its heading {src:docs/07-release-notes.md#L421}; it names 3 versions in its entries.

**1.0.3**. Retired: Local sessions and the Copilot CLI adapter {src:docs/07-release-notes.md#L430}; Confirmation for `sudo`, `chmod -R`, `docker rm`, `terraform apply` and the like {src:docs/07-release-notes.md#L431}; Hook config {src:docs/07-release-notes.md#L433}.

**1.0.2**. Added: Short command and setup {src:docs/07-release-notes.md#L426}. Retired: Long command {src:docs/07-release-notes.md#L432}.

**1.0.0**. Added: First release {src:docs/07-release-notes.md#L425}.

Versions of the 1.0.x range that no entry names, and that the compacted notes therefore describe only through their section {src:docs/07-release-notes.md#L421}: **1.0.1**.
