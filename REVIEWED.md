# Reviewed outside sources

Every outside skill, plugin, repo or piece of feedback reviewed for this workflow, newest first,
with the verdict and why. Check here before reviewing a source again; a re-review needs a reason
the earlier verdict did not cover (a new version, a changed need). A verdict is about fit with
this setup, not the quality of the source.

**What is measured:** cost is, from local OpenTelemetry and a small report script, and a monthly
scorecard (`scorecard.py`, see the README) reads cost per commit, churn, new traps and review
hit rate. Skill evals still wait on `claude plugin eval` leaving early access. With one
developer an adoption's effect is read beside the next month's scorecard, never as proof of
cause; until a reading exists it is judged by feel and by recorded defects in each project's
knowledge docs.

## 2026-12-23 — ethilume (mzsan/ethilume)
- **Source:** https://github.com/mzsan/ethilume at e9e47d8 (MIT, created 2026-12-21, 6 stars). Read
  through the GitHub API: README, SKILL.md, builder-rules.md, the file list, and a pattern search of
  three of its four scripts. Nothing was installed or run.
- **What it is:** a skill that reviews screens, flows and prompts for manipulative design, gives a ship,
  fix, rework or step back call, and offers fair versions from 25 sample components (any product, AI,
  fintech, banking).
- **Verdict:** rejected; one idea kept.
- **Reason:**
  - Its description covers almost any design critique, plus any sign-up, pricing, notification or AI
    screen, so it would compete with the installed interface, writing and accessibility skills and the
    design critic.
  - It ships 16 test briefs, but its README says it "hasn't been benchmarked yet".
  - The components carry their own styling, and 10 of the 25 are for fintech and banks. The main project
    has its own design system.
  - No safety concern in the three scripts searched: no network calls and no running of other programs.
    The fourth, build_gallery.py, was not checked.
- **Kept:** a fair-choice check for screens where someone pays, agrees, shares data or leaves. None was
  found in the review skills or the design critic here.
- **Trial:** a `fair-choice` row for the design critic was tested on 2026-12-23 and dropped: without it,
  the critic already caught the planted fault on three of three unfair mock screens (one run each).
- **Reconsider if:** it publishes with-and-without results for its test briefs, or a project here needs a
  full review of a checkout or cancellation flow.

## 2026-12-23 — Repo-specific regression benchmark from shipped changes (r/ClaudeWorkflows card)
- **Source:** the auto-generated r/ClaudeWorkflows "Selected Workflow" post "Build a Repo-Specific Claude
  Code Regression Benchmark from Previously Shipped Changes" (its "workflow value 79/100" is its own),
  drawn from an r/ClaudeCode comment. Read as pasted text; the linked Trailhead plugin was not read.
- **What it is:** take about five shipped, routine changes, restore the repo to just before each, remove
  later Git history, give Claude the original ticket and rules, and run each several times. Score
  unnecessary files, decisions made without asking, weakened tests and broken rules. Chain tasks to see
  drift.
- **Verdict:** rejected; one idea kept.
- **Reason:**
  - Too few runs: five tasks three times is 15 per model. The RELAI benchmark (2026-12-18 entry) used 45
    per cell, and its authors said only large differences show at that size.
  - Removing Git history does not stop leaks here: auto memory and past session transcripts can hold the
    answer too.
  - Each run in the main project needs its own checkout and databases, and the full PHP suite takes about
    11 minutes.
  - The everyday advice is mostly in place: plans mark files Create, Modify or Delete, the implementer
    stays inside the files in scope, and the controller compares `git diff --stat` with them. See the
    2026-12-13 scope prediction entry.
  - The card reports no results from using the method.
- **Kept:** an idea, not adopted: its four-part scorecard, applied to real work during a model trial
  instead of replays. "Decisions made without asking" is the one part with no measure found here.
- **Reconsider if:** two models must be compared for the implementer and live trials cannot settle it.

## 2026-12-22 — Prompting Claude Opus 5.6 (Anthropic docs)
- **Source:** platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6.
  Read in full by a fetch helper, which reported each section; none of its prompts were tested here.
- **What it is:** Anthropic's guide to how Opus 5.6 differs from Opus 5.5, with sample prompts for
  effort, progress updates, check-ins, slow commands, compaction, length, calculations, visuals and
  refusals.
- **Verdict:** no change to the workflow or apps; two tips kept for the owner.
- **Reason:**
  - It is written for apps that call the API directly, and says Claude Code builds its own prompts. Its
    first advice is to keep Opus 5.5 prompts unless a behaviour it describes shows up.
  - Already covered: the slow-command reminder (seen in a session that day), progress updates (task list
    and wrap-up), and approvals enforced outside the prompt (the workflow gate and auto mode rules). A
    search of the skills and scheduled prompts here found no old style rules that drop grammar.
  - Its prompt for fewer check-ins is left out: Anthropic warns it can weaken adherence to other
    instructions and slightly raise the chance of disrupting other agents.
  - The main project's app is configured for Sonnet 5.5 and Haiku 5.5; there, Opus is only a fallback for
    working out costs.
- **Kept:** two tips, not rules. Add "Make visuals look better." when a page's looks matter (Anthropic
  reports 15–40% more output tokens). Ask for the working step by step when a question wants only a
  number.
- **Reconsider if:** an app feature moves to Opus 5.6 (read the effort, `max_tokens` and refusal sections
  first), or sessions often stop to ask about minor side effects.

## 2026-12-22 — SkillUnit (Elecash/skillunit)
- **Source:** github.com/Elecash/skillunit at 10cb655 (21 Dec 2026), MIT, 9 stars, created 18 Nov. Both
  READMEs, the audit method and the audit server's dependencies read through `gh api`; nothing installed
  or run.
- **What it is:** a checker for SKILL.md, CLAUDE.md and AGENTS.md files that no longer match the code. An
  MCP server has the agent audit the docs and checks that each finding quotes real lines from the doc and
  the code; a test library ties doc sections to unit tests, so CI fails when they drift.
- **Verdict:** tool rejected; one idea kept.
- **Reason:**
  - The monthly knowledge drift check already does the audit: each claim checked against origin/main,
    file:line quoted, every finding confirmed before it is reported.
  - The test half is built for JavaScript test runners; the main project is PHP with no JavaScript build,
    so it would need a bridge of its own.
  - "Stale skills are worse than no skill" is 15.7% against 17.1%, on changed APIs only; overall the
    existing skills scored 49.2% against 21.3% without. It is the author's own study.
- **Kept:** an idea, not adopted: one full sweep of the main project's knowledge bundle. The drift check
  found a stale claim in 7 of 20 notes (19 Nov) and 8 of 20 (2 Dec), 15 of 40 in all. At 20 notes a
  month, the 375 live notes take about 19 months. Checking only that named files exist would catch
  little: 13 of 318 paths did not match, and most of those looked at were shortened or deliberate.
- **Proposal:** none yet. A sweep is to be proposed after the Haiku and Sonnet trial ends with the 2 Jan
  2027 run, using the arm that won.
- **Reconsider if:** a project with a JavaScript test runner keeps a skill or CLAUDE.md that drifts.

## 2026-12-22 — Slipstick (bdurrahman/slipstick)
- **Source:** github.com/bdurrahman/slipstick at 4651c42 (21 Dec 2026), MIT, 2 stars, one day old; by way
  of an r/ClaudeWorkflows card (1yqgzdp, workflow value 78/100). README and SKILL.md read through `gh
  api`; the script was searched for risky calls, not read in full. Nothing installed or run.
- **What it is:** a skill that has Claude write a multi-step calculation on a text sheet; a Python script
  does the arithmetic, checks units, compares the result with a guess written first, and shows how far
  each assumption moves the answer.
- **Verdict:** rejected.
- **Reason:**
  - Figures here already come from scripts and queries, and a keyword search of the CHANGELOG and this
    log found no unit or arithmetic mistake it would have caught.
  - Its description triggers on any answer with two or more steps of money, percentages or rates, so it
    would load for most cost and measurement answers.
  - Its test (565 planted mistakes, 41 missed) measures the script, not Claude; the author has not
    measured Claude's error rate with or without it.
  - Safety: standard library only; no network call or `eval` found.
- **Kept:** nothing. Noted: writing a rough expected range before calculating caught 97% of inputs
  slipped by a factor of 10 or 1,000 in the author's test (a best case: same author for guesses and
  sheets).
- **Reconsider if:** a wrong unit or a slipped factor reaches a report or a decision.

## 2026-12-22 — Three-pass, test-verified security audits (r/ClaudeWorkflows card, r/ClaudeCode 1yqpfgb)
- **Source:** an auto-generated r/ClaudeWorkflows "Selected Workflow" post (1yqt50a, workflow value
  78/100), read as pasted text. No comments; the original comment was not read.
- **What it is:** a defensive audit in three passes: list untrusted inputs and where they end up, with no
  findings; review one sink class at a time, at most 20 places, with file:line and the escaping present;
  fix only what a harmless local failing test reproduces. If a broad request is refused twice, narrow it
  to one route or file.
- **Verdict:** rejected.
- **Reason:**
  - The installed `/security-audit` (cloudflare/security-audit-skill, adopted 1 Nov) does this more
    strictly: it maps entry points and sinks, has scoped and "quick" runs with an agent budget, marks a
    finding `confirmed` only with source evidence and a local check, and keeps a coverage ledger.
  - `security-review` (stage 6) and a weekly security scan cover changes.
  - The card itself says it may need extending for authorization, SSRF and business logic, and reports no
    results.
- **Reconsider if:** a `/security-audit` run proves too costly to repeat each quarter; then try this
  lighter shape.

## 2026-12-21 — Layered TASK/WORK/PROGRESS memory files (r/ClaudeWorkflows card, r/ClaudeCode 1ypuw09)
- **Source:** an auto-generated r/ClaudeWorkflows "Selected Workflow" post (workflow value 78/100), read
  as pasted text. Score 2, no comments.
- **What it is:** AGENTS.md for repository rules (CLAUDE.md points to it); a gitignored scratch folder
  with a verbatim TASK.md, a WORK.md for the current step (reset at each commit) and FINDINGS.md;
  committed PROGRESS, HISTORY, PLAN, STYLE, ARCHITECTURE and DECISIONS files. After compaction, read
  WORK.md first and stop to reconcile if it, TASK.md and the summary disagree.
- **Verdict:** rejected.
- **Reason:**
  - Covered: the knowledge bundle and CLAUDE.md hold repository rules; compaction summaries keep the
    owner's words verbatim and point to the full transcript; plan files with carry-over, plan status read
    from git, and open-items files of long-running sessions hold working state.
  - Hand-off documents were rejected on 2, 3, 4, 6 and 25 Nov and 3 and 6 Dec.
  - The card itself notes the post gives no rules for when to read or write each file, and no failure
    cases.
- **Kept:** nothing. Stop-and-reconcile on a conflicting summary is too small for a rule of its own.
- **Reconsider if:** a compaction summary is found to have dropped or changed an owner instruction that
  the work then broke.

## 2026-12-21 — AgentEfficiency (YuvaDevelop/AgentEfficiency)
- **Source:** github.com/YuvaDevelop/AgentEfficiency, main at 8b86ebc (20 Dec 2026). Apache-2.0, 7 stars,
  created 15 Dec. Read as data through `gh api`; nothing installed or run.
- **What it is:** a skill, a lean `ae-worker` agent (5 tools), a doc-graph tool `og` with an MCP server,
  the outside `rtk` shell-output compressor, and terse ASD-STE100 rules for agent briefs. Claims −47%
  cost, −65% tokens on 8 tasks of its own.
- **Verdict:** package rejected; one idea trialled.
- **Reason:**
  - Its installer writes a global `CLAUDE.md` (deliberately absent here), a PreToolUse hook on every Read
    and an MCP server, and fetches `rtk`. Clear-language briefs are already covered by a clear-language
    skill and the implementer's fixed report.
  - Its central claim holds here. Median first-call input, 7 days: general-purpose 55.9K (627 runs) and
    implementer 56.2K, both without a `tools:` line, against Explore 11.6K, a plan-checking agent 13.7K
    and the design critic 15.5K, which have one.
- **Kept:** a tool list for general-purpose and implementer.
- **Trial:** the tool lists were applied. Readout 4 Jan 2027.
- **Reconsider if:** helpers report missing tools in more than 2% of runs; then widen the lists or
  revert.

## 2026-12-21 — alyn.dev "Top 10 AI Skills This Week" (14 Dec 2026 list)
- **Source:** alyn.dev's weekly list, week of 14 Dec 2026, read through a fetch subagent. Ranked 50% by
  the pack's new GitHub stars that week, 35% alyn usage, 15% its own score; the page promotes its own
  `npx alyn-cli` installer and MCP. Repositories read as data through `gh api`, nothing installed or run.
- **Verdict:** reject all ten. Nothing changed.
- **Already reviewed (7), verdicts stand:** mattpocock/skills (Code Review), rea, Ponytail, superpowers
  and ECC (14 Nov and 2 Dec entries); context-mode (Ctx Doctor, 19 Nov); cloudflare/security-audit-skill
  (1 Nov).
- **New: heygen-com/hyperframes** (Apache-2.0, 111k stars, main at 59f8b50). Writes HTML and renders MP4
  video. The owner's video requests in 30 days were real recordings of an app for app reviewers, which a
  rendered video cannot replace.
- **New: tt-a1i/archify** (Apache-2.0, 113k stars, v3.4.0, main at 35b2230). Turns ideas or codebases
  into interactive HTML diagrams. 3 of about 10,900 owner messages in 30 days asked for a diagram; the
  artifacts diagrams guide covers them, and diagram-design was rejected on 1 Nov for the same reason. It
  carries its own sponsors and community channels.
- **New: nextlevelbuilder/ui-ux-pro-max-skill** (MIT, 166k stars). General design knowledge. The design
  critic, the installed design skills and each project's design system cover it, as with taste-skill,
  impeccable and designtaste.
- **Kept:** nothing.
- **Reconsider if:** the owner needs a produced (not recorded) video, or starts asking for architecture
  diagrams often.

## 2026-12-21 — ccusagestatus (lucario-05/ccusagestatus)
- **Source:** github.com/lucario-05/ccusagestatus, pinned at dd1fb53 (17 Dec 2026). No license, 0 stars,
  2 commits, created 17 Dec. Read as data through `gh api`; nothing installed or run.
- **What it is:** a Claude Code plugin whose hook module (`hooks/register.ts`, 17.7 KB) appends to the
  status line this session's compaction count, subagents running and spawned, subagents by model (a
  non-Opus one turns red while running), and bars for the session and weekly usage limits. An optional
  extra adds a context counter through `npx -y ccstatusline@2.2.34`, run on every refresh.
- **Verdict:** rejected. Nothing changed.
- **Reason:**
  - The module has no network or file calls (21 grep hits, all the word "spawn"), but installing it runs
    an unvetted author's code in every session, and with no license it cannot be adapted.
  - Red for non-Opus subagents flags the deliberate Sonnet Explore choice every time.
  - Spend, including main session against subagents, is already tracked by existing reporting and
    `claude-cost`.
  - The optional counter would download and run an npm package on each status-line refresh.
- **Kept:** the idea of a live session and weekly usage-limit readout.
- **Reconsider if:** the owner wants that readout while working. Then write a small own mod with the
  plugin-authoring skill rather than install this one.
- **Applied (21 Dec):** the kept idea, as an own limit-warning add-on built with the plugin-authoring
  skill (no code from this repository), installed at user scope. Readout 20 Jan 2027: limit-stop days in
  30, against 8.
- **Feedback:** posted as lucario-05/ccusagestatus#1.

## 2026-12-21 — Shared progress.json and read-only agent dashboard (r/ClaudeWorkflows card)
- **Source:** the r/ClaudeWorkflows card "Coordinate Multiple Coding Agents with a Shared progress.json
  and Local Read-Only Dashboard" (77/100), from an r/ClaudeAI post linking
  lebedevpa/agent-progress-panel. Evaluated from the pasted card; the repository was not read.
- **What it is:** a repo-owned `docs/progress.json` of stages, tasks, owner, status and open questions;
  AGENTS.md or CLAUDE.md rules to mark tasks doing and done and pick the next one; a 127.0.0.1 dashboard
  showing task and agent state, commits, uncommitted files, tests run on a clean copy of HEAD, and deploy
  parity.
- **Verdict:** rejected. Nothing changed.
- **Reason:** every part is in place or was rejected before.
  - Task file: plan status read from git, GitHub issues and `Fixes #N` commits. A ticked list is a claim
    (2026-12-03 entry); a separate task store was rejected with Kanban Pro (2026-11-16).
  - Task pickup: one worktree and branch per session, which also settles the overlap the card leaves
    unsolved.
  - Open questions with defaults: a decision-page skill, and approvals wait for the owner's yes in chat.
  - Agent state and permission waits: the app sidebar's needs-input state and a morning scan of sessions.
  - Clean-HEAD tests: each worktree runs its own suite on its own databases, one full run at a time under
    the test lock.
  - Deploy parity: checked live after each deploy, and by scheduled health checks.
  - Same outcome as "2026-12-10 — Solo parallel workflow".
  - Evidence is the author's own: score 0 and 3 comments at 22 minutes old.
- **Kept:** nothing.
- **Reconsider if:** two sessions take the same task without noticing, or the morning scan misses a
  session waiting on the owner.

## 2026-12-21 — VOICE.md personal writing style (r/ClaudeWorkflows card)
- **Source:** the r/ClaudeWorkflows card "Use a structured VOICE.md to make Claude Code follow your
  personal writing style" (78/100), from an r/ClaudeAI post promoting the author's format and `voicemd`
  npm checker. Evaluated from the pasted card; the repository and package were not read or run.
- **What it is:** a `VOICE.md` in the home folder with style rules, each marked Always, Usually,
  Sometimes or Never; a line in the global `CLAUDE.md` to follow it for text sent as the user; `npx
  voicemd check` to validate it.
- **Verdict:** rejected. Nothing changed.
- **Reason:**
  - Little is written here in the owner's own voice. In the last 30 days of transcripts: 824 `gh` issue,
    PR or comment commands (mostly bug reports in the owner's repositories, which aim for clarity, not
    voice) and 4 email sends. A clear-language skill and the Concise style already cover clarity.
  - Every message, post or email needs the owner's yes, so the owner reads the wording first. No
    rewording of such a draft by the owner was found on record.
  - The card loads it from a global `CLAUDE.md`, which is deliberately absent here and flagged by a local
    check.
  - The checker is downloaded code that would have to run. Its 24 tests and kappa 0.93 are the author's
    own claims, from a post with one upvote and no comments.
- **Kept:** the idea of concrete Always and Never rules in place of labels like "friendly but
  professional".
- **Reconsider if:** the owner starts sending regular writing in their own voice through Claude
  (newsletters, cover letters, replies to people). Then a short rules list kept as a skill, written by
  the owner, earns its place.

## 2026-12-20 — Test-integrity hash manifests and pre-write hooks (r/ClaudeWorkflows card)
- **Source:** the r/ClaudeWorkflows card "Protect Test Integrity in Long Claude Code Runs with Pre-Write
  Hooks and Hash Manifests" (78/100), drawn from the r/ClaudeAI post "I ran Fable 5.2 on max effort for
  23 hours". Evaluated from the pasted card.
- **What it is:** a SHA-256 manifest of test files kept outside the worktree, a PreToolUse hook that
  denies Edit and Write on test paths, a manifest check plus `git diff` at checkpoints and in a Stop
  hook, and test changes made only in a separate approved change. The card supplies no hook config and no
  evidence that it worked.
- **Verdict:** rejected. Nothing changed.
- **Reason:**
  - The workflow is test-first, so blocking test edits blocks normal work: 741 commits in the main
    project touched tests between 15 Nov and 20 Dec.
  - A hash manifest adds little that `git diff` does not already show, and stage 6 review reads that
    diff.
  - The problem has not shown up: 249 of the 741 removed an assertion line and 14 removed more than they
    added. Seven of those 14 diffs were read, long ones in part, and none weakened a test to make it
    pass. The other seven were judged by commit title only.
  - Same conclusion as "2026-11-15 — Test-integrity Stop hook". New in this card: the manifest and the
    write block.
- **Kept:** the 15 Nov fallback: if a weakened assertion is caught, a commit-time check in the workflow
  gate for a test diff that removes more assertions than it adds, with no reason in the commit message.
- **Reconsider if:** a weakened or vacuous test gets through review, or long unattended runs start
  without a review before the push.

## 2026-12-19 — "Seven security projects for defenders to start now" (Anthropic, 18 Dec 2026)
- **Source:** https://claude.com/resources/articles/seven-security-projects-defenders-start-now, by
  Anthropic's Cybersecurity Lead; the second in the series reviewed on 2026-12-14. Read through a
  web-fetch agent.
- **What it is:** seven projects, each with a small first step: searchable logs for agents, a current
  estate map, recovery, faster patching, AI review and a threat model on every change, planning for
  overlapping incidents, and post-quantum cryptography.
- **Verdict:** no workflow change.
- **Reason:** most of its steps are already covered by scheduled checks here, and the rest is out of
  scale for one developer. The comparison itself is not published.

## 2026-12-18 — "1.2M GitHub stars, 6 skills: most made Claude Code, Codex and Antigravity worse" (RELAI blog)
- **Source:**
  https://relai.ai/blog/1-2m-github-stars-6-skills-most-made-claude-code-codex-and-antigravity-worse (17
  Dec 2026), read with WebFetch. Its arXiv paper was not read.
- **What it is:** a benchmark of six popular skill packs (superpowers, mattpocock/skills,
  addyosmani/agent-skills, Ponytail, pstack, andrej-karpathy-skills) on Claude Code (Opus 5.5, Sonnet
  5.5), Codex and Antigravity. 15 real bug fixes from MergeReady-Bench, 3 runs each, 45 runs per cell,
  1,260 in all. A run counts if it is merge-ready: hidden tests, build, lint, type checks and a review
  for scope, fit and test quality.
- **Verdict:** nothing to adopt; it supports the current workflow.
- **Reason:**
  - **18 of 24 skill-and-agent cells scored below no skill**, 2 tied, 4 above. Most skills also cost more
    (Opus up to +48%, Codex up to +138%). No significance test; the authors say only large differences
    show at this sample size.
  - **Superpowers was the only skill that helped Opus** (22 against 20 of 45), within chance. Stage 4 is
    unchanged.
  - **Its main finding matches the main project's setup.** The skills teach general process the models
    already follow; runs failed on repository knowledge (where a change belongs, the formatter, which
    helper to reuse). That project's CLAUDE.md, the knowledge bundle and the code-review corrections
    tables supply that. The post's advice to build a skill from your own review corrections is the same
    idea.
  - **False red-run claims:** with mattpocock's TDD skill, Sonnet's final reports were accurate in 81% of
    runs against 94% without, and five claimed new tests failed before the fix when the logs showed
    otherwise. Stage 4 already requires the failing test's output (the red run) quoted, and the
    implementer agent reports it. That skill is not installed here (`writing-for-agents`,
    `improve-codebase-architecture` and `retro` are).
  - **Ponytail** gained only on Codex (+4), so the 2026-11-10 rejection stands.
  - **Limits:** unattended bug fixes only; no planning, brainstorming, review or interactive use; skills
    forced on; the post does not say whether a project CLAUDE.md was present. It promotes RELAI's
    agent-eval-loop plugin, which is not needed: skill evals run under `plugin eval`.
- **Kept:** nothing.
- **Reconsider if:** a repeat with significance tests, or with a project CLAUDE.md present, shows
  superpowers or `writing-for-agents` lowering merge-ready results.

## 2026-12-18 — Shipwright (EdgeCaser/shipwright, `1239a35`)
- **Source:** EdgeCaser/shipwright (MIT, 15 stars, last push 17 Dec 2026), listed in the plugin
  directories as "Leeward". Read as data: README, AGENTS.md, the orchestrator and red-team agents, the
  pass/fail gates, the failure modes, the workflow contract, the output standard and one script (12 of
  673 files). The package scan found nothing. Nothing was installed or run.
- **What it is:** a product-management toolkit: 46 skills, 7 agents and 17 chained workflows for
  requirement documents, strategy documents, quarterly goals, sprint and launch plans, plus a red-team
  agent that critiques a finished document with CLEAR, DEFEND or ESCALATE verdicts.
- **Verdict:** rejected; no ideas adopted.
- **Reason:**
  - **It is built for a product team handing work to engineers.** Its gates require a named owner and due
    date on every action, acceptance criteria on stories and meeting notes. The owner works alone and
    builds the code.
  - **A near copy was rejected on 2026-11-02** (thepmcode decision-support): no owner prompt across the
    project transcripts asks to critique, stress-test or red-team a plan, and brainstorming (stage 2) and
    stage 6 review already cover it.
  - **Its best rule already exists here.** The "Decision Frame" (recommendation, trade-off, revisit
    trigger) is what a decision-page skill and this log's "Reconsider if" line already ask for.
  - **The red-team agent overlaps stage 6** and is written for documents, not code.
  - **Size and install:** 8.5 MB; installing runs Node scripts that write into `.claude/` and edit
    `CLAUDE.md`.
- **Kept:** nothing. Noted only: its red-team agent says a review must be free to find nothing ("a review
  that always finds something becomes theater"). The bundled code-review skill asks for at least five
  findings where they exist; that skill is Anthropic's, and nothing on record shows the floor causing
  harm here.
- **Reconsider if:** the owner starts writing requirement or strategy documents for other people to act
  on.

## 2026-12-17 — Rethinking Claude Code best practices (Lydia Hallie, claude.dev blog)
- **Source:** https://claude.dev/blog/rethinking-claude-code-best-practices/, 16 Dec 2026. Read in full
  as text. None of its prompts or scripts were run.
- **What it is:** how to run long unattended sessions by moving steering, approving, checking and
  starting from the person to the model, auto mode, deny rules, the sandbox, hooks, CI and a main
  session.
- **Verdict:** rejected as a setup; two points kept.
- **Reason:**
  - Mostly in place already: instructions without shouted rules, PreToolUse hooks for hard rules, a fresh
    review before a push to the main project's main branch (trial to 28 Dec), and one session starting
    others.
  - A Stop hook that runs the tests was rejected on 15 and 21 Nov: the PHP suite takes about 11 minutes.
  - Cloud sessions do not fit work that needs local databases.
  - Deny rules for git commands that discard work: about 180 uses in 30 days of transcripts, and no
    recorded loss. They would interrupt often.
- **Kept:**
  - `/doctor prompt-audit` lists instructions the current model no longer needs and changes nothing until
    told to. Suggested to the owner; not run.
- **Reconsider if:** a project has a suite under 30 s, or a
  git discard loses work.

## 2026-12-17 — How the Claude Code team uses artifacts (Kevin Martin, claude.com)
- **Source:** https://claude.com/resources/articles/how-the-claude-code-team-uses-artifacts, 16 Dec 2026.
  Read as text.
- **What it is:** examples of private web pages the Claude Code team makes with Claude, among them one
  page that holds all the design decisions for a feature.
- **Verdict:** partly adopted.
- **Reason:** decisions were spread over many sessions, and the morning scan listed them without their
  options. One page lets the owner answer them in one sitting. The other uses needed no workflow change.
- **Kept:** a decision-page skill, and a step in the morning scan that updates one standing private page.
  The first full run, on 17 Dec, put 8 decisions from 4 sessions on it. Not tested: whether its "Open
  session" links work inside the page.
- **Reconsider if:** the owner stops answering from the page, or the scan's page step fails repeatedly.

## 2026-12-17 — seo-audit (andyjessop, Skillfiles public library)
- **Source:** app.skillfiles.dev/skills/84b0892b-a564-4279-bcd0-0ef5858b3b13, version 1, CC-BY-4.0. Read
  1 of 7 files (SKILL.md, in the browser); the six supporting files need an account and were not read.
  The library's own security check says "Could not check". Nothing downloaded, installed or run.
- **What it is:** instructions for a one-off, read-only SEO audit of a site (live pages and source) that
  ends in a prioritised Markdown report.
- **Verdict:** rejected.
- **Reason:**
  - A daily SEO check already covers titles, descriptions, canonicals, Open Graph tags, sitemap,
    robots.txt, 404s and redirects against a baseline, and pulls Search Console weekly.
  - The skill keeps no history, so it cannot show what changed.
  - Same conclusion as the 2026-11-16, 2026-11-30 and 2026-12-03 SEO reviews.
- **Kept:** its duplicate-address check, which the daily check did not do.
- **Reconsider if:** the owner wants a one-off audit of keywords and messaging, which the daily check
  covers only in part.

## 2026-12-16 — "Auto-compaction vs a true new session" (r/ClaudeAI 1ylepat, arkheiaai/agent-token-audit)
- **Source:** a Reddit post and comments, read as pasted text. The linked repo was not read; nothing
  installed or run.
- **What it is:** one high-volume user's token counts. Turns after two or more compactions averaged 229k
  tokens against 101k in fresh sessions (2.26x). The fix is a PreCompact and SessionStart hook that asks
  for a handover note of 15 lines or fewer, then /clear and a new session.
- **Verdict:** rejected.
- **Reason:**
  - Measured here (main sessions since 1 Dec: 161 sessions, 152 compactions): mean context per call was
    171k before any compaction in a session's first 150 calls, and 179k after two or more, 1.05x.
    Estimated input cost per call was about 1.15x.
  - The auto-compact window is already 300k. The median context before a compaction was 267k.
  - Restarting saves little: the first call after a compaction had a median of 109k, and a new session's
    first call 83k, before any re-reading.
  - Already covered: the 300k/500k nudge, the 120k nudge for role sessions, and "unrelated work starts in
    a new session". Pre-compact hooks were rejected on 18 Nov and a structured handoff on 6 Nov.
  - The post compares two weeks of different work.
- **Kept:** two larger costs found while checking. First calls after an idle hour were 34% of estimated
  input cost in sessions compacted twice or more. New sessions start at a median of 83k tokens; what
  makes that up was being measured.
- **Reconsider if:** the auto-compact window is raised well above 300k.
## 2026-12-16 — safe-anything (erkamyaman/safe-anything)
- **Source:** https://github.com/erkamyaman/safe-anything at 95df5cc (MIT, 1,192 stars, created 22 Nov
  2026), by the author of rust-anything and unslop-anything. README, rule list, status and privacy pages
  read with gh api; nothing installed or run.
- **What it is:** a Rust command-line scanner with about 115 pattern rules for code flaws, leaked
  secrets, mobile, cloud and Docker config, AI agent settings, and locked dependencies checked against
  OSV.dev. Also a Claude Code plugin, an MCP server and a GitHub Action.
- **Verdict:** rejected.
- **Reason:**
  - No rule for Blade's unescaped output was found in its rule list or code rules. It does check raw SQL calls such as whereRaw.
  - It matches patterns and does not trace data: its status page says a command built in one statement
    and run in another is not flagged.
  - Mostly covered already: a weekly security scan (dependencies, secrets, the week's risky diffs),
    /security-review on pending changes, and a package scanner for outside code.
  - Under four weeks old, and many recent fixes are for missed vulnerabilities, so a clean result means
    little yet.
- **Kept:** its wider list of secret types. The weekly security scan now also looks for Google API and
  OAuth keys, newer OpenAI keys, SendGrid, Mailgun, Hugging Face and Groq keys, Slack and Discord
  webhooks, and passwords inside URLs. Each pattern matched a planted sample. Over the current default
  branch of every local git project they made two matches, both in test fixtures. Older history was not
  searched.
- **Reconsider if:** it adds Blade rules and data tracing, or one scanner is wanted in GitHub Actions.

## 2026-12-15 — Run Claude Code Like a Studio (r/ClaudeWorkflows card)
- **Source:** the r/ClaudeWorkflows "Selected Workflow" card "Run Claude Code Like a Studio: Multi-Agent
  Ownership, Integration, and Review Boards for Large Projects" (value 77/100), drawn from an
  r/ClaudeCode post about an isometric action game. Only the card was read; the original post could not
  be opened. The card says no rules file, briefs, card format or prompts are provided.
- **What it is:** one main session acts as producer and integrator over department agents. Each agent has
  a brief and exclusive files, commits only its own work and reports breakage elsewhere instead of fixing
  it. A development journal records decisions. Playtest notes are numbered, assigned to a department and
  cited in commits. Visual assets go through review cards marked Change or Accept, with notes.
- **Verdict:** rejected.
- **Reason:** nearly every step already exists here.
  - Shared rules and briefs: CLAUDE.md, the knowledge bundle, and the brief template in subagents.md.
  - File ownership: one writer per set of files, each in its own worktree; a gate refuses a subagent's
    git add -A.
  - Report, don't rewrite: the implementer's fixed report (status, blockers) and the "for later" list
    sessions.
  - Journal: Decision and Trap entries in the bundle.
  - Numbered feedback cited in commits: GitHub issues, and the Fixes #N or Bug: none line a gate requires
    on full and shrunk commits.
  - Visual review: a design critic agent (ship, polish or rework), in one project only.
  - Producer session: a controller over sessions was already rejected (2 Nov, 14 Nov, 2 Dec), and a
    single integrator on 13 Dec, because it would queue every session behind it.
  - Evidence: the counts (579+ fixes, 421 review cards, 126 models rebuilt) are self-reported activity
    with no comparison to a simpler setup.
- **Kept:** an accept/change board for artwork with a note on each piece. Not proposed.
- **Reconsider if:** a project here gets a large batch of art to review, or the author publishes the
  rules file and briefs.

## 2026-12-14 — "Giving defenders the advantage in the AI transition" (Anthropic, 11 Dec 2026)
- **Source:** https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition,
  by Anthropic's Cybersecurity Lead, the first of a series. Read through a web-fetch agent.
- **What it is:** an argument that most AI-enabled intrusions exploit known, fixable weaknesses. It gives
  six defender steps: reduce internet exposure by checking a public scan index against your inventory;
  patch internet-facing critical flaws within 24 hours (checking CISA KEV); require phishing-resistant
  sign-in; cut standing access and rotate keys; use EDR with a decided response; and centralise logs that
  agents read read-only, treating log text as untrusted.
- **Verdict:** no workflow change.
- **Reason:** most of its steps are already covered by scheduled checks here, and the rest is out of
  scale for one developer. The comparison itself is not published.

## 2026-12-14 — maximaize (C33NIE/maximaize)
- **Source:** https://github.com/C33NIE/maximaize (MIT, 13 stars, v0.1, created 10 Dec 2026; Python,
  standard library only). Read through gh api only; nothing installed or run.
- **What it is:** a skill plus `scripts/mine_history.py`. The script reads past Claude Code, Codex,
  Gemini and ChatGPT sessions and keeps corrections, standing rules and repeated asks into a preference
  profile file of its own (`profile.md`). The skill then plans with acceptance criteria and no questions
  to the user (it stops only before irreversible or outward-facing steps), executes, and runs up to four
  diff-only self-review passes with rotating lenses. Afterwards it appends corrections to the profile.
- **Verdict:** rejected.
- **Reason:**
  - The profile duplicates auto memory, which holds the owner's corrections with their reasons, and
    stage-9 `/retro`, which turns repeated feedback into checks or rules. A second store would drift from
    both.
  - Planning with no questions skips dev-workflow stage 2, where the owner approves the spec, and any
    choice that is the owner's. Its stop before push, deploy or delete already exists.
  - The miner reads every project's transcripts, including sensitive ones. Its redaction covers keys,
    tokens and email addresses but not project names, so sensitive text would land in a profile file
    outside the reach of the name check.
  - Its self-review loop is weaker than stage 6: code-review in fresh subagents, plus simplify and
    security-review.
- **Kept:** an idea, not proposed. A check the owner keeps asking for after "done" (its "repeated
  follow-ups") marks a missing step. A one-off read-only count of post-done follow-ups in transcripts
  would show whether any step keeps getting skipped.
- **Reconsider if:** /retro or memory stops catching repeated corrections, or the owner asks for the
  post-done follow-up count.

## 2026-12-13 — The Perfect Workflow, with Git, GitHub, and SSH (tutsplus, 2011)
- **Source:** https://code.tutsplus.com/the-perfect-workflow-with-git-github-and-ssh--net-19564t, by
  Jeffrey Way, 18 Apr 2011. Read through a web-fetch agent.
- **What it is:** commit locally and push to GitHub over SSH. Clone the repo into the server's web-served
  folder, then set a GitHub post-receive hook to POST to a PHP file whose only content is a backtick `git
  pull`.
- **Verdict:** rejected. Nothing to learn.
- **Reason:**
  - No public address can start a deploy here.
  - The article's hook URL has no secret or signature check, so anyone who finds it can trigger a pull.
    Its only protection is an obscure filename.
  - It clones into the web root, which usually exposes .git.
  - It logs in to the server with a password and never covers SSH keys.
- **Kept:** nothing.
- **Reconsider if:** a site starts deploying by webhook, or a site is served straight from a git
  checkout's root.

## 2026-12-13 — Reviewing Large Claude Code Changes with Scope Prediction (r/ClaudeWorkflows card)
- **Source:** the r/ClaudeWorkflows "Selected Workflow" card "Reviewing Large Claude Code Changes with
  Scope Prediction, Risk Triage, and Independent Diff Review" (value 78/100), drawn from an r/ClaudeAI
  comment. No rule text, prompt template or scripts are given.
- **What it is:** an eight-step review routine.
  1. Claude lists the files it expects to change before coding.
  2. Afterwards, one line per changed file says why it changed and what breaks if it is wrong.
  3. `git diff --stat` is compared with the prediction, and unexpected files are reviewed first.
  4. Files are triaged by risk.
  5. A CLAUDE.md rule asks for a commit per step.
  6. The small commits are reviewed in order.
  7. A second model reviews only the goal and the diff.
  8. Tests, preferably seen failing first, confirm behaviour.
- **Verdict:** rejected.
- **Reason:** every step already exists.
  - Predicted scope: plans mark every file Create, Modify or Delete, and a plan check flags unmarked
    files before the build.
  - Unexpected files: the implementer stays inside the files in scope and stops with a blocker if it
    needs more. Its fixed report lists the changed paths.
  - Risk triage: dev-workflow's "run `diff --stat` before a full diff". Stage 6 runs code-review at
    medium (high for data, auth or money paths), plus security-review for sensitive surfaces.
  - Commit per step, reviewed in order: subagent-driven-development commits each task, and a close-out
    step gathers leftovers before the next.
  - Independent diff-only review: code-review runs in fresh subagents without the build chat. The plan
    checker and the design critic never receive the author's verdict.
  - Tests seen failing first: the implementer's required red run.
- **Kept:** nothing. The per-file "what breaks if this is wrong" line is not written down anywhere, but
  the scope stop and risk-based review already cover what it is for.
- **Reconsider if:** a change lands that touched a file outside its plan without anyone noticing.

## 2026-12-13 — Eval-Driven Multi-Agent Development with Worktree Lanes (r/ClaudeWorkflows card)
- **Source:** the r/ClaudeWorkflows "Selected Workflow" card "Eval-Driven Multi-Agent Development with
  Worktree Lanes, Revert Controls, and Visual Release Gates" (value 79/100), drawn from an r/ClaudeAI
  post about a browser-game agent harness. No repo, templates or scripts are linked.
- **What it is:** a central coordinator session assigns one git worktree "lane" per task, each with owned
  files. Each lane fixes its pass rule before the work and proves each fix with a control that fails when
  the fix is reverted. Checks get planted known-bad inputs. Performance is compared with ABBA and A/A
  runs, and visuals are checked by rendered captures, a blind before/after critic, eight viewports and
  two languages. A known-failure ledger records the commit that caused each failure. Lanes hand off in a
  READY format to a single integrator that merges and runs the release gate.
- **Verdict:** rejected.
- **Reason:** nearly every step already exists here.
  - Guidance index, per-folder rules, decision log: the knowledge bundle (index.md, Decision and Trap
    entries) and the path-scoped rules trial (.claude/rules css.md, migrations.md).
  - Lanes with owned files: bin/worktree add, and the rule that two writing sessions never touch the same
    files.
  - Coordinator: the desktop app's linked sessions and a daily scan of what is waiting on the owner. A
    separate controller was already rejected on 2026-12-02 (devtoli).
  - Pass rule fixed first: the acceptance command in every implementer brief.
  - Revert control: the implementer's required red run.
  - Planted known-bad inputs: mutation testing, rejected the same day (omniproof).
  - Rendered-output checks, critic and viewports: CLAUDE.md's screenshot rule, and a design critic agent,
    which gets screenshots by width and theme and never the author's verdict.
  - READY handoff: the implementer's fixed report and each session's wrap-up note.
  - Single integrator: each worktree pushes branch:main itself, rebasing if refused, and nothing moves
    local main. One integrator would queue every session behind it.
  - What does not fit: the main project's suite runs green, so there is no known-failure ledger to keep;
    there is no second UI language; and no project tunes performance with ABBA runs.
- **Kept:** nothing.
- **Reconsider if:** a "what did X save?" cost answer turns on a difference small enough that day-to-day
  noise matters (the A/A idea), or a suite starts carrying known failures.

## 2026-12-13 — omniproof (Nytrevy/omniproof)
- **Source:** https://github.com/Nytrevy/omniproof (MIT, 5 stars, created 10 Dec 2026; Python, standard
  library only). Read through gh api only; nothing installed or run.
- **What it is:** an Agent Skill plus a deterministic Python engine. Before the work, the agent writes a
  contract of checkable requirements and freezes it, after taking a baseline. Afterwards, verifiers run
  the tests, recompute numbers, check citations and scan for secrets. An adversarial auditor (38 rules
  plus mutation testing on changed lines) and a regression check follow. A hash-chained evidence ledger
  produces a VERIFIED / PARTIALLY_VERIFIED / UNVERIFIED report. The agent's own claims never count as
  proof.
- **Verdict:** rejected.
- **Reason:**
  - The rule already exists: dev-workflow stage 5 (verification-before-completion), the implementer's
    required red run, CLAUDE.md's "report what you ran and what it returned", and the done / done,
    unverified endings.
  - Its strongest check, mutation testing (`mutation.py`), works on the Python AST only. It cannot check
    PHP or any JavaScript.
  - Its benchmark is self-graded: 95.1% on cases the engine was tuned on, and 77.8% on its last blind
    run.
  - It adds a per-task JSON contract, a baseline and a separate run to every task.
  - Weakened tests were already measured on 2026-11-15 (test-integrity Stop hook entry): none found in a
    sample, with a commit-time check kept on file in case one is caught.
- **Kept:** nothing.
- **Reconsider if:** a weakened or vacuous test is caught slipping through review, or mutation testing
  becomes available for PHP.

## 2026-12-13 — site-cli-creator (hoaj/site-cli-creator)
- **Source:** https://github.com/hoaj/site-cli-creator (MIT, 6 stars, created 31 Mar 2026, last pushed 6
  Dec; TypeScript/Bun). Read through gh api only; nothing installed or run.
- **What it is:** a Claude Code / Copilot / Cursor plugin. The user does a task once in Chrome while it
  records the calls the site's own frontend makes (shapes, not values). It then generates a compiled Bun
  CLI, also an MCP server, that repeats the task signed in as the user. Each plugin gets a scheduled
  drift check against the live site and a feedback skill that files an issue when the site changes.
- **Verdict:** rejected.
- **Reason:**
  - The generated CLIs act on a site through the owner's signed-in browser session. Agents here never
    handle credentials or sessions.
  - Each plugin goes to its own GitHub repo, public by default, with a release workflow that builds
    binaries. Pushing and publishing need the owner's yes every time.
  - Nothing needs it. Its own README says to use an official API where one exists, and the outside
    services these projects use are reached through their APIs. One project's sync with an outside
    service, for example, uses that service's API with a user key and already reports a rejected key and
    skipped date ranges.
  - It needs Bun, a plugin marketplace install, and agent-driven Chrome.
- **Kept:** nothing. Its drift check suits a tool that scrapes a site's private calls, and no project
  here does that.
- **Reconsider if:** a task needs a site with no API that the owner uses often, and the owner accepts an
  agent acting through their session.

## 2026-12-13 — Benchmark context-compression plugins with matched runs (r/ClaudeWorkflows card, r/ClaudeCode 1yjsgku)
- **Source:** an auto-generated r/ClaudeWorkflows "Selected Workflow" post (its "workflow value 78/100"
  is the card's own score), summarizing an r/ClaudeCode test of the Context Mode plugin 2.2.17. 28
  headless runs across 8 tasks on Sonnet 5.5, 1 to 3 runs per task.
- **What it is:** an A/B method. Run the same tasks with and without the plugin in fresh folders, with
  versions pinned and other plugins off. Record context tokens, cost, API calls, correctness and local
  storage, then compare by task size. The author's results: a 2,000-line log went from 151K to 33K tokens
  (about $0.63 to $0.13); small tasks were about 6% larger (about 1,000 tokens of plugin overhead);
  longer sessions made 2–3x more API calls; the local database was 9.1 MB.
- **Verdict:** rejected.
- **Reason:**
  - It tests the same plugin rejected on 2026-11-19, and that rejection rested on safety, not cost. Its
    hook reroutes Bash, curl and large reads to its own tool, which runs them as the user, past the
    Bash/Read guard hooks. It also journals every prompt and command. The post measures only savings.
  - Its results agree with the 19 Nov measurement: large raw output is where it helps, with a ceiling of
    about $55 a week here. Large output is already kept off the main thread by background jobs, subagents
    and a guard on large requests.
  - The method is already covered: costs are measured from a week of real transcripts with `claude-cost`,
    and skills from `plugin eval` and skill-creator benchmarks. Staged runs at 1 to 3 per task are weaker
    evidence.
- **Kept:** nothing.
- **Reconsider if:** the 2026-11-19 condition is met (it runs only as an after-the-fact shrinker, without
  rerouting commands).

## 2026-12-12 — rust-anything (erkamyaman/rust-anything)
- **Source:** https://github.com/erkamyaman/rust-anything (MIT, about 16,000 stars, created 16 Nov 2026),
  from a pasted "newer skills" list.
- **What it is:** a tool for porting one function (or a whole command or server) to Rust. It records what
  the original code does, replays every case against the port, and passes only when all of them match.
  `analyze` ranks what is worth porting without using a model.
- **Verdict:** rejected.
- **Reason:** it supports PHP, but nothing measured in these projects is slow from computation. The main
  project's slow paths are network fetches and database queries. Running a Rust port from PHP would also
  need a native extension on a managed server.
- **Kept:** nothing.
- **Reconsider if:** a profile shows a hot pure-computation function in one of the projects.

## 2026-12-12 — unslop-anything, second look (erkamyaman/unslop-anything)
- **Source:** the same repo as the 2026-12-02 entry, now 374 commits past 37c3e79, from the same pasted
  list.
- **Verdict:** still rejected.
- **Reason:** the 2 Dec condition for another look (a detector that reads Blade) is not met.
  `scripts/detect.js` on HEAD still has no `blade` or `.php` handling.
- **Kept:** nothing.
- **Reconsider if:** the same condition as the 2026-12-02 entry.

## 2026-12-12 — ratchet (itsthecsguy/ratchet)
- **Source:** https://github.com/itsthecsguy/ratchet (MIT, 526 stars, created 28 Nov 2026, Rust).
- **What it is:** a linter for CLAUDE.md, AGENTS.md and SKILL.md files (bad frontmatter, stale paths,
  symbols and scripts, broken links, a baseline for existing warnings), plus a binary that compiles
  `rule` blocks into PreToolUse hooks that block or ask before a command runs.
- **Verdict:** the tool is rejected. One idea is kept.
- **Reason:** it installs as a binary (including `curl | sh`) and rewires the hooks. Command blocking
  already exists (a gate hook, `permissions.deny`), and size rules already run as tests (a
  knowledge-bundle test, the dev-workflow.md word limit).
- **Kept:** idea only. The knowledge-bundle checker here warns on broken links only to `.md` targets. It
  does not check code paths named in backticks. The knowledge bundle is known to drift (about 35% stale
  at the last measurement). A warning for named repository paths that no longer exist would catch part of
  that. This pairs with the 2026-12-06 `stale_after` / re-check idea.
- **Reconsider if:** the owner asks for a drift check on the knowledge bundle or on skills.

## 2026-12-12 — skill-distill (sybil-solutions/skill-distill)
- **Source:** https://github.com/sybil-solutions/skill-distill (MIT, 1,450 stars, created 21 Nov 2026).
- **What it is:** a skill that turns a good session into a skill for a cheaper "student" model, runs the
  student three times per version in tmux, and patches the skill until the student's results match the
  original.
- **Verdict:** rejected.
- **Reason:** the owner uses only Claude models. The student needs another agent harness and a local or
  open-weight model server. Model-cost savings here come from routing work such as Explore to Sonnet
  instead.
- **Kept:** nothing.
- **Reconsider if:** the owner starts running an open-weight or local model for repeat tasks.

## 2026-12-12 — walle (sidharthrajaram/walle)
- **Source:** https://github.com/sidharthrajaram/walle (MIT, 603 stars, created 1 Dec 2026, Swift, macOS
  13+).
- **What it is:** a menu bar app and CLI that finds what coding agents leave behind (agent temp folders,
  old Claude Code versions, half-written git packs, Codex worktrees). It shows each item's size,
  remembers what to keep, checks every 10 minutes and deletes on approval.
- **Verdict:** rejected.
- **Reason:** it installs with `curl | bash` and runs a watcher that deletes files. An existing cleanup
  routine already covers worktrees and loose work. Measured on the owner's Mac on 12 Dec, its main
  targets are small: the agent temp folder is 80 MB, and Claude Code versions are 552 MB (2 kept). The
  largest Claude folder, session transcripts at 7.9 GB, is outside its rules.
- **Kept:** nothing.
- **Reconsider if:** those leftover folders grow to several GB.

## 2026-12-10 — Solo parallel workflow: worktrees, shared notes, human queue and context hand-offs (r/ClaudeWorkflows card)
- **Source:** an auto-generated r/ClaudeWorkflows "Selected Workflow" post (its "workflow value 77/100"
  is the card's own score), summarizing one r/ClaudeCode comment. No commands, templates or measured
  results.
- **What it is:** six steps for one person running several sessions at once. (1) One git worktree and
  branch per task. (2) One local session per worktree. (3) A shared notes folder that each session reads
  at the start and writes to at the end. (4) A queue file of actions only the human can do. (5) A
  hand-off note and a fresh session at about 70% context. (6) Subagents only for read-only research.
- **Verdict:** rejected.
- **Reason:** every step is already in place or was rejected before.
  - Steps 1–2: `bin/worktree add` from `origin/main`, with its own databases per checkout, and app
    sessions in their own worktrees.
  - Step 3: each long-running session's own open-items file, memory and cross-session messages. Each
    session owns its file, and only one session writes the workflow repo, which settles the card's own
    unsolved question of who writes what.
  - Step 4: a morning scan of what is waiting on the owner, and the rule that approvals, pushes and
    settings wait for the owner's yes in chat.
  - Step 5: hand-off documents were rejected on 2, 3, 4, 6 and 25 Nov, 3 Dec and 6 Dec. Compaction
    summaries, `hand_off_to_session` and open-items files cover it.
  - Step 6: mostly true already (Explore, a plan checker, web-fetch). The `implementer` subagent writing
    code for one task of a plan is a deliberate exception.
  - It overlaps the 2026-12-03 (aibrush) and 2026-12-06 (durable context) entries.
- **Kept:** nothing.
- **Reconsider if:** two sessions start writing the same notes file, or the morning scan misses something
  that only the owner can do.

## 2026-12-09 — designtaste (ethanplusai/designtaste)
- **Source:** https://github.com/ethanplusai/designtaste (MIT, created 3 Dec 2026, 286 stars; read
  through gh api only)
- **What it is:** a Claude skill (`design-taste`), a free gallery of standout sites, and a remote MCP
  server for that gallery that needs no sign-in (designtaste.wtf). The skill takes every design value
  from a reference site: it picks an anchor site, reads its styles with a Playwright script
  (`extract-style.mjs`), clones its layout, then rebuilds the page around the person's product and writes
  a BRAND.md.
- **Verdict:** rejected.
- **Reason:** it starts a design from a reference site, and every project here already has a design
  system (a design-system bundle and design critic agent, a brand file, a shared design guide or a draft
  look). Its "small change" mode only matches the existing system, which those already do. Using it would
  mean installing Playwright and running its script, and connecting an outside MCP server: a settings
  change that would also send design searches about sensitive topics to a third party.
- **Kept:** an idea only. A design spec where every value (font, colour, size, spacing) names where it
  came from. And for a project with no design file (some have only CLAUDE.md), its BRAND.md outline is a
  usable template.
- **Reconsider if:** the owner starts a brand file for one of those projects, or wants outside references
  for a new look.

## 2026-12-07 — durdn.com "Git: 12 curated git tips and workflows" (Dec 2012)
- **Source:** https://www.durdn.com/blog/2012/12/05/git-12-curated-git-tips-and-workflows/
- **What it is:** a 2012 blog list of 12 git tips: wrap long lines in diffs, a global HTTPS proxy, clone
  a single branch, diff one file between branches, list deleted files, search history with `git log -S`,
  copy a commit from another repo with `format-patch | git am`, make another branch the new master with
  `merge -s ours`, add an empty first commit and rebase onto it, start a branch with no history
  (`--orphan`), edit an older commit with an interactive rebase, and stash one file with `stash
  --keep-index`.
- **Verdict:** rejected.
- **Reason:** four tips break standing rules. Replacing master (tip 8) and adding a new first commit (tip
  9) rewrite main, and nothing moves main. Editing an older commit (tip 11) needs `git rebase -i`, and
  interactive git commands don't work in this environment. Stashing one file (tip 12) ends with `git
  stash pop`, and the stash is shared across worktrees, so it is never popped. The proxy tip (tip 2) also
  puts a username and password in the git config. The other tips are already in use (`git log -S`,
  diffing one file between branches), are covered another way (`bin/worktree add` instead of a
  single-branch clone, an existing landing method instead of cross-repo `format-patch`), or are personal
  taste (wrapping long lines in diffs).
- **Kept:** nothing.
- **Reconsider if:** a task needs to bring a single commit across from an unrelated repository and the
  current method fails.

## 2026-12-06 — Durable context: decision ledgers, intentional hand-offs and hooks (r/ClaudeWorkflows card)
- **Source:** an r/ClaudeWorkflows "Selected Workflow" card (77/100) on an r/ClaudeCode comment. No
  templates, hook configuration or measurements; one author's report. Nothing read beyond the card;
  nothing run.
- **Verdict:** rejected; no workflow, skill or settings change.
- **Reason:** seven of its eight steps exist and were each declined before:
  - CLAUDE.md as an index: the main project's points to the knowledge bundle, capped at 400 lines by a
    test.
  - Dated decision ledger: 126 Decision concepts in the bundle; a separate decisions file was rejected on
    4, 7, 11 and 20 Nov.
  - Dated hand-off before /clear: `hand_off_to_session`, compaction summaries and long-running sessions'
    open-items files; rejected on 4, 6, 20 and 25 Nov and 3 Dec.
  - Session-start hook printing state: the NOW.md card, rejected 5 Dec.
  - Broken rules into hooks: already the practice (command and workflow gates, a pre-push hook, the
    parity and name checks).
  - Compaction as fallback: the default; reviewed 18 and 26 Nov.
- **Kept:** step 3, provenance per claim: observed or inferred, when, and how a later session can
  re-check it. In one project's bundle 349 concepts carry `generated:` but only 2 carry `verified:`, and
  none says how to re-check. With philosopher-OKF's `stale_after` (5 Dec), a "re-check by / how" field
  checked by the bundle checker would target the bundle's drift (about 35% stale at the last count). An
  idea only; a change to the checker and the bundle rules waits for the owner's say.
- **Reconsider if:** the owner asks for check-by dates or re-check instructions on knowledge-bundle
  concepts.

## 2026-12-05 — philosopher-OKF (frypan05/philosopher-OKF)
- **Source:** github.com/frypan05/philosopher-OKF. MIT, HTML/Markdown, 119 stars, created 8 Oct 2026,
  last pushed 11 Oct. Read with `gh api` only (README, SKILL.md, core workflow, source policy, one domain
  file); nothing installed or run.
- **What it is:** a skill that turns any topic into one self-contained HTML study page, research-paper
  style, with web research capped by depth. Its rules live in an OKF bundle (12 study domains, a
  workflow, writing and source rules).
- **Verdict:** rejected; no workflow, skill or settings change.
- **Reason:**
  - It makes one-off explainer pages for learners. The projects it was considered for already keep their
    own knowledge in OKF bundles and other material, with a design guide that their pages are checked
    against.
  - Its research step sends web searches built from the topic, which for those projects would carry
    sensitive subjects to outside services.
  - Its install path is `npx skills add`, which the rule against running downloaded code rules out.
- **Kept:** an idea, not adopted: each concept carries `stale_after` (a check-by date) beside `status`.
  The bundle checker here checks `status` only, and the bundles drift. A checker warning on a passed
  check-by date would be a separate change to the checker and the bundle rules, on the owner's say.
- **Reconsider if:** the owner asks for check-by dates on knowledge-bundle concepts.

## 2026-12-05 — rota (psardana/rota)
- **Source:** github.com/psardana/rota. Latest commit a898538 (2 Dec); MIT, Go, 8 stars, created 29 Nov
  2026. Read with `gh api` only (README, the Claude Code hooks and skill); nothing installed or run.
- **What it is:** a local scheduler daemon (launchd service, SQLite, menu bar app, MCP server) that
  agents ask before resource-hungry work. It answers go, wait, wrap up or pause, around the user's
  blocked time and CPU/RAM limits. By default it is advisory; an optional enforcer mode runs commands
  through pueue.
- **Verdict:** rejected; no workflow, skill or settings change.
- **Reason:**
  - An existing gate hook (2 Dec) already does the part that matters, more strictly. It refuses a
    resource-hungry Bash command unless it runs through a wrapper, which waits for the one available slot
    and for free memory. Rota's default only asks the agent to follow its skill. A transcript check on 5
    Dec found 70 gate refusals and 445 runs through the wrapper in three days.
  - It adds a 6-day-old daemon installed by `curl | sh`, and hooks on SessionStart, every Bash call,
    every tool result, Stop and SessionEnd, each with a 15-second timeout.
  - Booking work a week ahead and blocked time have no need here: the large jobs are suites and builds
    started by sessions, not scheduled renders.
- **Kept:** nothing. The gaps the 5 Dec check found (a `composer test` suite, and large commands inside
  `sh -c "…"`) belong in the gate hook, not in a scheduler; that fix waits for the owner's yes.
- **Reconsider if:** the owner wants agents held off the Mac during set hours.

## 2026-12-05 — A bounded NOW.md printed by a SessionStart hook (r/ClaudeWorkflows 1ybqp1j)
- **Source:** an r/ClaudeWorkflows "Selected Workflow" card (78/100) on an r/ClaudeAI comment. There is
  no repository and no measured result.
- **Verdict:** rejected; no workflow, skill or settings change.
- **Reason:**
  - Each piece already exists, split by owner instead of in one global file:
    - Long-running sessions read their `open-items.md` at the start and rewrite it each turn, which is
      its "refresh when a block ends".
    - A daily scan says what each session waits on.
    - MEMORY.md loads in every session.
    - Progress is read from git.
  - One global `NOW.md` loaded into every session would put sensitive projects' state into every other
    project's session, and the reverse.
  - A hand-kept global status page has failed here already. One project's hand-kept roadmap panel was
    dropped on 3 Nov, and the hand-kept knowledge bundle drifts (about 35% stale at the last check). Its
    weekly review and 120-line cap are more upkeep, with nothing to enforce them.
  - It overlaps the handoff entries of 6 Nov, 11 Nov (session rotation), 25 Nov and 3 Dec (aibrush).
- **Kept:** its precedence rule (linked source over the index) matches the existing "read the file before
  trusting a count written here" lines in the skills here; nothing to add.
- **Reconsider if:** a new session repeatedly starts without knowing work that open-items, memory and the
  morning scan already hold.

## 2026-12-05 — Raw-log search as Claude Code memory (brain-recall)
- **Source:** an r/ClaudeWorkflows "Selected Workflow" card (78/100) on an r/ClaudeAI post. It names
  0xTaoZ/brain-recall (MIT, Python, run through `uvx brain-recall mcp`). Neither the post nor the
  repository was read; nothing was installed or run.
- **Verdict:** rejected; no workflow, skill or settings change.
- **Reason:**
  - Exact past details can already be found without an index. The app's transcript search
    (`search_session_transcripts`) and `grep` over the session `.jsonl` files return the passage, not a
    summary. Memory notes and the knowledge bundle hold the facts meant to last.
  - "Keep CLAUDE.md short, rules only" is already done: the main project's CLAUDE.md points to the
    knowledge bundle and is capped at 400 lines by a test.
  - The store is 8.1 GB in 614 transcripts. An index would make another copy of all of it, held safe only by the tool's own secret
    filter, which the card says is unspecified. That is the same reason as claude-mem (19 Nov).
  - The evidence is one user's 29 questions; the 17-to-28 gain is measured against built-in memory alone,
    with no transcript search to compare.
- **Kept:** nothing.
- **Reconsider if:** transcript search keeps failing to find a past session that grep would have found,
  as counted in a session's notes.

## 2026-12-04 — Guarded Claude Code workflow (CLAUDE.md memory, verify gates, CI parity, adversarial review)
- **Source:** an r/ClaudeWorkflows "Selected Workflow" card (77/100) on an r/ClaudeCode post ("what my
  Claude Code setup looks like after 280 commits"). The post itself was not read.
- **Verdict:** rejected; no workflow, skill or settings change.
- **Reason:**
  - Seven of its ten steps are already in place, usually stricter. CLAUDE.md plus the knowledge bundle is
    the memory (stage 8). Full suites must exit 0 before a commit (stage 5). The done / unverified / not
    done / blocked endings are its "evidence or it did not happen". security-review covers auth paths
    (stage 6), and the main project's tests already check that another user cannot reach someone else's
    data (32 test files).
  - CI on every push with auto-merge does not fit here. The main project's CI runs once a day on purpose.
    Work lands by `git push origin
    <branch>:main` after local suites, not through PRs.
  - Human approval for every deploy goes against the choice made here: agents run the deploy block
    themselves. Stage 7 already asks for an impact and rollback plan before a migration on live data or
    an auth change.
  - A secret scan in CI was measured and declined on 12 Nov (Open Net Worth entry): there are no
    committed secrets across all branches.
- **Kept:** a note, not proposed: a separate fact-check pass on new public copy. A docs skill drafts from
  the code and the owner approves each wording; a separate check rechecks the public pages.
- **Reconsider if:** a false claim ever reaches a public page. Then add a fresh-subagent fact check to
  the docs skill.

## 2026-12-03 — r/ClaudeWorkflows: multi-session git handoffs and independent visual acceptance reviews (aibrush)
- **Source:** an auto-generated r/ClaudeWorkflows "Selected Workflow" post, "Multi-session Claude Code
  workflow: Git-based handoffs and independent visual acceptance reviews" (its "workflow value 78/100"
  comes from its own generator), summarising an r/ClaudeAI post about the aibrush painting project. No
  templates, prompts or configuration given; the repository was not read; nothing run. It proposes a task
  file of small items with one implementation session each; compact git-tracked state per "department"
  (capped at 4 KB) instead of chat history; a fresh acceptance session, given the commit and brief but no
  author reasoning, that runs the full suite and reviews output crops at 1:1 and 4x, rejecting work that
  passes tests but looks wrong; a fresh docs-against-code check after each block; separate tooling,
  publishing and coordination roles; clean-room benchmarks; and a context-free judge of final artifacts.
  Author-reported: about 2,300 commits and 490 sessions in eight days.
- **Verdict:** reject; no workflow, skill or settings change.
- **Reason:** every step is already covered.
  - Task file, one item at a time: plan tasks in `docs/superpowers/plans/`, a close-out step between
    tasks, one commit per task.
  - Git handoffs instead of chat: commits with workflow trailers; progress is read from git; long-running
    sessions keep local open-items files and memory.
  - Fresh acceptance with no author reasoning: a plan checker and a design critic are briefed without our
    verdict; `code-review` at stage 6.
  - Full suite from the delivered commit: stage 5, all suites, exit status checked.
  - Visual review that overrides passing tests: the critic gets 2x crops in both themes, and the project
    rule that the suite asserts markup, not behaviour, sends geometry and colour to screenshots.
  - Docs against code: the monthly knowledge drift check, and a docs skill for the user guide.
  - Separate roles: one session is the sole writer of the workflow, and review and monitoring sessions
    are separate.
  - Capped state: CLAUDE.md capped at 400 lines by a test; one concept per file.
  - Benchmarks: skill evals under `plugin eval`; the Haiku and Sonnet trials measured cost.
  - Its scale (hundreds of sessions, millions of tokens per artifact) does not fit these projects. It
    overlaps the 2026-11-25 handoff and review-gate rejection and 2026-11-26 "Orchestrating
    orchestrators".
  - Its only validation is self-reported, in a project promotion.
- **Kept:** a note, not adopted: their acceptance session re-runs the full suite itself instead of
  trusting the author's report; here the stage-5 suite run is the author's, and `code-review` does not
  re-run tests.
- **Reconsider if:** a session is found to have reported a suite pass that a re-run does not reproduce.
  Then the stage-6 reviewer re-runs the narrowest covering tests from the delivered commit.

## 2026-12-03 — r/ClaudeWorkflows: Claude as an AI SEO strategist
- **Source:** an auto-generated r/ClaudeWorkflows "Selected Workflow" post, "Claude as Your AI SEO
  Strategist: From Data Analysis to Organic Growth and Technical Optimization" (its "workflow value
  98/100" comes from its own generator), summarising an r/ClaudeAI post. No repository or prompts given;
  nothing run. It proposes feeding Search Console, Ahrefs and Google Analytics exports to Claude to find
  keyword gaps; articles with quick-answer blocks, question headings, comparison tables and internal
  links; FAQ schema; an /about page with Organization, Person and AboutPage schema; robots.txt allowing
  AI crawlers and an llms.txt; weekly audits, IndexNow pings and Core Web Vitals work. Author-reported
  results: 5 to 1,000+ clicks a week after 96 articles.
- **Verdict:** reject as a workflow; no workflow, skill, settings or site change.
- **Reason:** checked live on 3 Dec against three sites here.
  - Search Console analysis and weekly audits: a scheduled monitor already pulls Search Console weekly
    into its archive and crawls the sites daily.
  - Ahrefs is paid; Google Analytics would add a tracker to sites whose public pages make privacy
    promises.
  - The long-article programme conflicts with the rule that public copy is owner-approved wording; the
    2026-11-30 seo-me review already set "a content programme starts" as the reconsider point.
  - robots.txt: all three sites already allow every crawler.
  - llms.txt and IndexNow: absent on all three (404); the 2026-11-30 review left them a product decision
    per site.
  - FAQ schema: one site already has a JSON-LD FAQ partial for its tools pages.
  - Its only validation is the author's report.
- **Kept:** offered, not adopted: none of the three home pages carries JSON-LD, and `/about` is 404 on
  each. An `Organization` and `WebSite` JSON-LD block per home page needs no new copy and could be done
  as a site change through each site's own workflow if the owner asks.
- **Reconsider if:** a site starts a content programme of articles, or the owner asks for the home-page
  JSON-LD.

## 2026-12-03 — phonedriver (hridaya423/phonedriver, npm 0.1.8)
- **Source:** an auto-generated r/ClaudeWorkflows "Selected Workflow" post, "Test mobile app flows with
  Claude Code and a phone-control MCP" (its "workflow value 78/100" comes from its own generator),
  summarising an r/ClaudeCode post. Tool: github.com/hridaya423/phonedriver, npm `phonedriver` 0.1.8,
  AGPL-3.0, created 8 Nov 2026, last push 3 Dec, 455 stars. Read: the pasted post, the README and the npm
  metadata. Nothing installed or run. An MCP server (`npx -y phonedriver mcp`) that drives an Android
  device, the iOS Simulator or an iPhone, returns numbered screen elements and a diff after each tap, and
  lets Claude test a flow and report bugs as reproduction steps. Runs can be saved and replayed without a
  model. It holds taps on payment and delete-account buttons for approval.
- **Verdict:** reject for now; no install, no MCP registration, no workflow or settings change.
- **Reason:**
  - Some projects here have no mobile app to test.
  - One iOS app here already has XCUITest targets: deterministic, run by Xcode, no model per run. Stage 5
    already checks the simulator, and computer use can drive it. Saved replay files would be a second
    test format beside XCUITest, not a gain.
  - `npx -y` fetches and runs the newest release each time. A 0.1.x package that changes daily and has
    `shell`, `files`, `clipboard` and `network` tools on the device needs its source read and a pinned
    version before it runs.
  - The payment hold matches button labels in a fixed set of languages, not icon-only buttons; the source
    post reports a batched case where the approval question did not reach the user.
  - It adds a Node dependency.
  - Its only validation is the author's benchmarks (planted signup bugs found in 9 of 9 runs; token and
    speed comparisons).
- **Kept:** nothing.
- **Reconsider if:** an iOS bug can only be measured on the real phone and the tools in hand cannot reach
  it: then a one-off simulator trial with a pinned version and its source read could show whether its
  `logs` tool reads device logs without root. Or exploratory testing of a new mobile flow keeps finding
  bugs that XCUITest missed.

## 2026-12-03 — awesome-web-scraping-skills (The-Web-Scraping-Insider)
- **Source:** github.com/The-Web-Scraping-Insider/awesome-web-scraping-skills: created 26 Nov 2026, last
  push 3 Dec, 11 stars, 1 fork, no license; regenerated daily from `data/*.yaml` by `scripts/render.py`.
  Read through the GitHub API (README, file tree, metadata). Nothing installed or run. A ranked list, not
  a skill, of 48 web-scraping agent skills from 21 vendors, scored by stars, installs and recent
  activity. Most are paid APIs that need a key; the rest are browser drivers and open-source libraries.
  Its quick picks lead with getting past Cloudflare and anti-bot systems, proxies, and scraping large
  commercial sites.
- **Verdict:** reject, for the projects it was reviewed for and for the workflow; no install, skill or
  settings change.
- **Reason:**
  - Those projects already fetch well without it: one reads structured data embedded in a public page
    with the Python standard library and fails loudly on a partial harvest; another pulls public and
    government data through an open-source scraper set, one source per process, with time limits and a
    per-source failure report.
  - Hosted scraping APIs see every URL and page fetched, which would reveal what the work tracks. The
    same objection rejected agentests the same day.
  - Anti-bot bypass and rotating proxies are a terms-of-service risk that should not be taken, and the
    sources in use are public pages that do not need them.
  - Each entry adds a Node install and usually an API key per repository.
  - JavaScript-only pages are already covered by the built-in browser and Playwright through Claude Code.
  - Its only validation is popularity counts; no accuracy or reliability measures.
- **Kept:** a note, not adopted: if a source turns into a JavaScript-only page, look first in its network
  requests for the JSON endpoint behind it before reaching for a browser or a scraping service.
- **Reconsider if:** a needed public source can only be read through a real browser and the built-in
  browser or Playwright cannot do it reliably; even then, prefer an open-source tool run locally over a
  hosted API.
## 2026-12-03 — agentests (feuersteiner/agentests, npm 1.0.1)
- **Source:** github.com/feuersteiner/agentests: MIT, TypeScript, created 1 Nov 2026, last push 2 Dec, 61
  stars, one author (189 commits); npm `agentests` 1.0.1 (17 Nov). Read through the GitHub API (README,
  `core/package.json`, the engines, the init presets, the file tree). Nothing installed or run. A rule is
  written in plain language in `.agents/tests/<id>/TEST.md`; the coding agent compiles it into yes-or-no
  questions, each behind a local glob and grep, plus pass, fail and skip example repositories. A
  pre-commit hook runs `agentests run --staged`, sends files the text checks cannot clear to an OpenAI or
  Anthropic model, one question per call, and blocks the commit on a failure.
- **Verdict:** reject; no install, no workflow, skill or settings change.
- **Reason:**
  - It is an npm devDependency (Node 22+, the Vercel `ai` SDK). The main Laravel project has no
    JavaScript toolchain and no package.json; the 2026-11-07 codemyrules rejection hit the same wall.
  - `run` and `eval` need an OpenAI or Anthropic API key in each repository's environment, even for a
    rule that uses only grep. That adds a secret per repository.
  - Every commit sends the contents of unmatched files to the provider, which rules it out for
    sensitive repositories, not only on cost.
  - Rules a check can catch here are already deterministic tests or guards, and stage 8 already says a
    trap a grep or test can catch gets that check. Fuzzy rules such as copy voice are handled when the
    copy is written, by writing and design-review skills.
  - Its only validation is the author's demo; model accuracy across its evals is on its roadmap, not
    measured.
- **Kept:** a note, not adopted: if a model-judged check is ever added, prove it first on near-miss
  examples that must pass and must fail before it can block a commit.
- **Reconsider if:** a fuzzy rule, such as policy wording in page copy, keeps slipping past the tests in
  real commits and a per-commit API cost is accepted; or the tool gains a mode that runs through Claude
  Code with no separate API key.

## 2026-12-03 — r/ClaudeWorkflows: phased specs, test gates, feature checklists, reversible commits
- **Source:** an auto-generated r/ClaudeWorkflows "Selected Workflow" post. It summarizes an r/ClaudeAI
  post about building an HTML slide editor. Its "workflow value 81/100" comes from its own generator. No
  repository link was given, so no code was read or run. It proposes a SPEC.md with fixed constraints and
  ten phases, each with a "done when" test; a FEATURES.md checklist ticked only after unit and browser
  tests pass; one feature at a time; one commit per verified feature; and a manual test in the target
  browser.
- **Verdict:** reject; no workflow, skill or settings change.
- **Reason:**
  - Every step is already covered. Specs and phases: stage 2 (brainstorming, spec approved by the owner)
    and stage 3 (writing-plans, then a plan check). "Done when" tests: each plan task's acceptance
    command and the stage table. One feature at a time: stage 4 task by task, with a close-out step
    between tasks. Tests before done, including in the browser: stage 4 TDD and stage 5 verification. One
    commit per verified feature: one commit per task.
  - A ticked checklist is a claim. Progress is read from git on purpose, because a commit with passing
    tests is evidence.
  - The test counts (about 680 unit and 110 browser tests) are reported by the author and could not be
    checked.
  - Same outcome as 2026-11-07, "AGENTS.md, features one at a time, real-database tests (TavoloFlow)".
- **Kept:** nothing.
- **Reconsider if:** a later post or the repository shows a SPEC.md or FEATURES.md template with a gate
  this workflow lacks, such as a phase gate that a hook enforces.

## 2026-12-02 — rashomon (altrace-dev-role/rashomon)
- **Source:** github.com/altrace-dev-role/rashomon, pinned at a1cb5b0 (v1.0-AutoSteer, committed 1 Dec).
  Apache-2.0, 145 stars, 967 commits since 18 Sep. Package scan: 9 of 2,812 files hit, all `*_test.go`
  fixtures for its secret detector. Read as data; never run. A Go hook binary on 8 events. It keeps a
  local, digest-only record of every tool call, checks at the end of each turn that a test or build
  passed after the last edit (and flags "done" claimed without one), and sends a pre-prompt "AutoSteer"
  brief with a dependency graph for Go and Python only.
- **Verdict:** reject.
- **Measured (7 days of transcripts):**
  - 127 main-session turns edited code; 0 ended with a failed last test run and a closing message that
    didn't say so.
  - Of 226 subagents that edited code, 2 had a failed last run and a silent report; both were stopped
    mid-run, not false claims.
  - 18 claimed a pass with no recognized test run. Both that were opened had run tests in forms the
    pattern missed (a `.venv` unittest, pnpm behind a PATH export).
  - Its own runner list misses `bin/test`, `php artisan test` and unittest summaries, and treats piped
    pnpm results as hidden.
- **Reason:** the false-"done" problem it targets isn't occurring here. CLAUDE.md's verification rules,
  the verification-before-completion skill and an existing workflow hook already cover it. It would add a
  binary call on every tool call on a machine that is already overloaded.
- **Kept:** nothing installed.
- **Reconsider if:** sessions start reporting work as done after a failed or missing test run.

## 2026-12-02 — unslop-anything (erkamyaman/unslop-anything)
- **Source:** github.com/erkamyaman/unslop-anything, pinned at 37c3e79 (v3.4.0, committed 2 Dec). MIT,
  2,237 stars, created 9 Nov 2026. Package scan: 0 hits in 113 text files. A skill with a design-reviewer
  persona, a 24-point score and its own `.unslop-anything/` state per project, plus `scripts/detect.js`,
  a 36-rule detector with no dependencies (it loads only `fs` and `path`). It is the seventh anti-slop UI
  tool reviewed, after impeccable, Hallmark, taste-skill, form-and-force, unslop-ui and SLOPDROP, and the
  first whose detector reads Blade.
- **Verdict:** reject.
- **Measured:** the detector was run under `node --permission`, read-only, on `git archive` copies of one
  project's main branch.
  - Web (494 files): 44 findings, none worth acting on. 31 are the design system's uppercase label style.
    The 7 "Oops" hits are messages that already name the cause and the next step. The rest are competitor
    names on a comparison page, a deliberate type marker and the brand font.
  - iOS (108 files): 9 findings. One may matter: an HTML reader page sets `maximum-scale=1`, which blocks
    zoom.
- **Reason:** it overlaps `better-interface`, `/interface-review` and the project's design-review agent,
  and its broad trigger would compete with `better-interface` for UI review.
- **Kept:** nothing installed.
- **Reconsider if:** a Blade-aware lint is wanted in CI; then its detector alone, pinned and run
  read-only, is the candidate.

## 2026-12-02 — alyn.dev "Top 10 AI Skills This Week" (23 Nov 2026 list)
- **Source:** alyn.dev's weekly list of ten skills, week of 23 Nov 2026.
- **Verdict:** reject all ten.
- **Already reviewed (9):** rea, superpowers, mattpocock, ECC, ponytail, impeccable and Academy Guide
  (anthropics/skills) are covered by the 14 Nov entry for the 9 Nov list. diagram-design was rejected on
  1 Nov. Hallmark falls under the taste-skill class (1 Nov).
- **New: mvanhorn/last30days-skill** (MIT, 79k stars; main at d82c139 when recorded, not pinned by the
  review). It researches a topic across Reddit, X, YouTube, HN, Polymarket and others, using the user's
  own API keys and logged-in browser sessions.
  - No demand: 0 of 9,866 owner messages in 30 days asked for social or trend research. All 225 keyword
    hits were pasted posts sent for evaluation.
  - It would hold API keys and logged-in sessions in a third-party tool.
  - A Reddit reader is already parked, waiting on Reddit's API approval.
- **Kept:** nothing.
- **Reconsider if:** the owner starts asking for trend or social research.

## 2026-12-02 — claude-model-router (Manuele-T/claude-model-router)
- **Source:** github.com/Manuele-T/claude-model-router, pinned at 71067a6 (committed 1 Dec). MIT, 37
  stars, 65 commits since 2 Nov 2026. Read as data. A benchmark repo with one skill,
  `skills/model-router` (a 223-line SKILL.md and a plan guide); its scripts only read transcripts and
  draw charts. The author calls the benchmark results "strong hints, not proof" (API prices, mostly 2 to
  5 runs per setup).
- **Verdict:** reject the skill; one idea proposed as a trial.
- **Reason:**
  - Its description fires "always before spawning any Agent", which adds a routing step and a log line to
    2,000+ Agent calls a month. The author's own v2 round found the router "rarely paid off" and cost
    14–30% more on small codebases.
  - Mode 3 is a manual handoff: the owner pastes a command into a second terminal while a loop polls for
    up to 60 minutes.
  - It would override the agent definitions' pinned models (`implementer` and `Explore` on Sonnet) and
    keep its own decision log.
  - Measured here (30 days): main Opus sessions carry most of the spend (83 M output tokens and 34 G
    cache reads, against 27 M and 5.6 G for all subagents). The skill does not touch them.
- **Trial started (2 Dec):** split a large report-only reading job into pieces of about 400 lines (at
  most 1,500 each, up to 16) for Haiku helpers, with the lead checking every finding before keeping it.
  Basis: on an 85-page docs check, 16 Haiku helpers found 86 real errors for $1.69, against 37–40 for
  about $4 from Opus alone (5 runs each, blind-scored against 160 known errors). A scheduled
  knowledge-drift check now runs the Haiku arm blind beside its two Sonnet helpers on 2 Dec 2026 and 2
  Jan 2027, confirms items from both arms and logs each arm. The 2 Jan run states the result: a pass
  needs, over both runs, at least as many confirmed items, no more false items per confirmed item, and a
  lower cost (checked from the transcripts by model).
- **Kept:** nothing installed. Mode 3, the plan guide and the routing log are not proposed.
- **Note:** a separate Haiku implementer trial has had too few Haiku dispatches for a readout yet. It
  already tests "Haiku for coding" here.
- **Reconsider if:** the split-reading trial passes; then decide whether the split rule belongs in
  `subagents.md`.

## 2026-12-02 — devtoli (alphacrack/devtoli)
- **Source:** github.com/alphacrack/devtoli, pinned at 72b1d38 (committed 1 Dec). MIT, 4 stars, created
  28 Nov 2026, 11 commits; about 5,800 lines of Python and 1,800 of JavaScript. Read as data. A local web
  cockpit on :8080 in front of headless `claude -p` runs: a front-desk assistant that hands jobs to named
  workers, a "needs you" inbox, local voice, per-scope markdown memory with SQLite search, and an
  optional GitHub Actions label pipeline (`agent:spec` → spec → approve → `agent:build` → PR).
- **Verdict:** reject.
- **Reason:**
  - It duplicates the desktop app: named sessions, SendMessage, linked sessions and worktrees (572
    sessions in 30 days), and a scheduled waiting-on-me scan for its "needs you" inbox. A second control
    plane would split the record of what is running.
  - Onboarding copies its own `CLAUDE.md`, `AGENTS.md`, `.claude/settings.json` and six workflows into
    each repo, so each repo's rules would exist twice.
  - The Actions pipeline needs the Claude OAuth token or an API key stored as a repo secret, reachable by
    the build agent's own job.
  - `DEVTOLI_AGENT_PERMISSIONS=god` runs every agent with `bypassPermissions` and user-only settings,
    removing every hook and deny rule.
  - Four days old; its Conductor path is marked an "untested sketch".
- **Kept:** nothing. Candidate-versus-trusted memory is the knowledge bundle's `generated`/`verified`
  split; masking token-shaped strings is an existing secret-printing hook.
- **Reconsider if:** the owner wants Claude to work issues from GitHub Actions while the laptop is
  closed; even then, the first-party Claude GitHub App comes first.

## 2026-12-02 — Six MCP servers: Serena, Codebase Memory, Chrome DevTools MCP, Playwright MCP, GitHub MCP Server, Context7
- **Source:** a list dated 2 Dec 2026. Pinned: oraios/serena 46f5dca (27 Nov, custom license),
  DeusData/codebase-memory-mcp d5e39e5 (29 Nov, MIT), ChromeDevTools/chrome-devtools-mcp 5ed8a0f (2 Dec,
  Apache-2.0), microsoft/playwright-mcp 1c32920 (1 Dec, Apache-2.0), github/github-mcp-server 9b7b200 (1
  Dec, MIT), upstash/context7 41dfa8d (2 Dec, MIT). Package scan: Serena 0 hits; the others only
  invisible characters in C sources or a sanitizer test, test keys, a placeholder key in docs, and the
  public CrUX API key. Tarballs read as data; nothing built, installed or run.
- **Verdict:** reject all six.
- **Measured (30 days, all projects, 268,431 tool calls):** code reads 2,453 calls (about 3 M tokens);
  same-file re-reads in one transcript are 40% of that, about 1.3 M tokens a month, the only slice a
  symbol index clearly saves. 65 docs-site fetches, none for Laravel, Pest or PHP. 4,050 `gh` calls. Over
  13,000 browser calls across the built-in browser, Claude in Chrome and the preview tools.
- **Reason:**
  - **Serena:** its `claude-code` context steers code edits from Edit to symbol tools
    (`replace_symbol_body`, `rename_symbol` and others), which bypass the Write/Edit workflow hooks. The
    PHP language server is fetched at run time by npm or an unpinned GitHub release download, and Blade
    views are not PHP to it. It starts a web dashboard. Saving: at most the 1.3 M tokens above.
  - **Codebase Memory:** `curl … | bash` install; the installer strips macOS quarantine and re-signs its
    binary; `install` writes session, compaction, search and read hooks on by default (hooks need the
    owner's yes, and these would touch every project); a shared per-account daemon with no opt-in. Same
    small saving.
  - **Chrome DevTools MCP:** unchanged from the 25 Nov note: two browsers are already here and neither
    drives real Safari. Usage statistics are on by default, and the CrUX tool sends page URLs to Google
    unless turned off.
  - **Playwright MCP:** unchanged from the 4 Nov review: the same overlap; the README installs `@latest`
    with a persistent profile.
  - **GitHub MCP Server:** duplicates `gh`, which works; the default is a remote server with a token and
    many added tool definitions.
  - **Context7:** `searchLibraries` sends the task text as `query` to context7.com, plus telemetry;
    sending task text to a third party is not allowed for the sensitive projects. Demand is 65 docs
    fetches a month.
- **Kept:** nothing. If re-reads grow, a cheaper fix is a note to Read with offset/limit after the first
  full read, not a server; not proposed at 1.3 M tokens a month.
- **Reconsider if:** Chrome DevTools MCP, when a performance-trace task comes up that the built-in
  browser cannot do (then pin it and run it at local scope with `--no-usage-statistics` and
  `--no-performance-crux`). The others, no.

## 2026-12-01 — experienced-llms (developer88/experienced-llms)
- **Source:** github.com/developer88/experienced-llms, pinned at 3f56886 (committed 9 Nov). MIT, 1 star.
  Package scan: 0 hits in 42 text files. Read as data; not built or run. A Rust CLI and a skill: the
  agent logs rules into SQLite, and on the first log of each day an unattended LLM pass (for example
  `claude -p`) rewrites one global `EXPERIENCE.md` of up to 1,200 words, which the skill tells the agent
  to read at session start and "strictly obey".
- **Verdict:** reject.
- **Reason:**
  - It duplicates what is already here: one fact per file in memory (173 files, 61,062 words),
    per-project knowledge bundles, `consolidate-memory` run by choice, and a rules repo with a single
    writer. Even the 30 user and feedback memories would not fit its 1,200-word cap.
  - Install and update never verify a checksum (the release publishes `SHA256SUMS.txt`, but nothing reads
    it); `update` replaces the running binary in place.
  - The skill tells the agent to run `curl … | bash` itself when the binary is missing, which breaks the
    downloaded-code rule.
  - An unattended LLM rewrites a file the agent must obey, so a bad consolidation or an injected "rule"
    becomes a standing instruction with no human review. Rule changes here need the owner's yes.
  - Its legacy supersede path matches by substring, so a short rule text supersedes every active rule
    that contains it.
- **Kept:** nothing. Its "what not to record" list is already in the memory instructions here.
- **Feedback posted:** https://github.com/developer88/experienced-llms/issues/1. Four points: verify the
  release's already-published `SHA256SUMS.txt` in `install.sh` and `update`; have the skill ask the user
  to install rather than run `curl | bash` itself; supersede by fact id or exact match, not `LIKE '%…%'`;
  add a review step, or soften "strictly obey", for an unattended `EXPERIENCE.md`.
- **Reconsider if:** never as a memory store here; only if the current memory system is replaced.

## 2026-11-30 — Loadout (Aspect-621/Loadout)
- **Source:** github.com/Aspect-621/Loadout, pinned at 8a40eae (committed 30 Nov). MIT, 10 stars, created
  29 Nov 2026, plugin 0.3.2. Package scan: 0 hits in 16 text files. Read as data; not run. A Claude Code
  mod: a side panel with a dashboard (MCP status, model, context, usage; most rows need the status-line
  script to write a JSON file) and a list of installed skills with search, favorites and usage counts.
  Checking a skill adds a "load and follow it" note to every prompt.
- **Verdict:** adopt nothing.
- **Reason:**
  - All 532 sessions in the last 14 days ran in the desktop app. The README describes terminal layouts;
    whether the pane renders in the desktop app was not checked.
  - Skills are loaded by the workflow, not picked by hand: 1,151 Skill calls across 33 skills, driven by
    `dev-workflow.md` stages. The owner types the few slash commands they use.
  - The per-prompt note costs context every turn, and unchecking cannot unload a skill already read.
  - The dashboard duplicates `claude-cost`, the otelcol telemetry and an existing usage report.
- **Reconsider if:** the owner moves to the terminal CLI and wants a skill browser.

## 2026-11-30 — AI Skills Café (AISkillsCafe/ai-skills-cafe)
- **Source:** github.com/AISkillsCafe/ai-skills-cafe, pinned at ee32e6b (committed 30 Nov). 5 stars,
  created 21 Nov 2026, no license file. Package scan: 0 hits in 646 text files. Read as data; not run.
  The source of aiskillscafe.com, a static catalog refreshed nightly: 333 skills from 22 repos (10
  hand-picked sources, plus repos found by GitHub topic with at least 2,000 stars) and 281 MCP Registry
  tools.
- **Verdict:** adopt nothing.
- **Reason:**
  - Nothing to install. Each listed item would need its own review anyway.
  - It ranks by popularity (stars, topic tags, registry owner match), not by vetting. It does not scan
    scripts or hooks.
  - No license, so even its updater scripts cannot be reused.
  - 10 of its 22 skill repos (125 of 333 skills, 38%) are already in this file. The rest (google/skills,
    openai/skills, K-Dense science skills, firebase and others) match no current work.
- **Kept as an idea:** a shortlist of candidates to look through. Each pick still gets a normal review:
  pin a sha, run the scan, read the code.
- **Feedback posted:** https://github.com/AISkillsCafe/ai-skills-cafe/issues/1. Three points:
  `publisher()` takes the second domain label, so a 0-star third-party server, `locker.github`, gets the
  official GitHub badge; two other servers are titled "Github" beside GitHub's own; the repo has no
  license file.
- **Reconsider if:** the owner wants a standing scan for new skills. Then run a monthly read-only diff of
  its `skills.json` against this file.

## 2026-11-30 — loreto-mcp (kopias/loreto-mcp)
- **Source:** github.com/kopias/loreto-mcp, pinned at 819f86f (committed 24 Nov). MIT, 46 stars, created
  2 Apr 2026, version 1.3.0. Package scan: 0 hits in 12 text files. Read as data; not run. An MCP client
  for loreto.io: free harnesses (rules, sampling settings, a gates check, a loop-guard hook, a reviewer)
  for 69 open-weight models, and a paid ($5) repo harness built on Loreto's server.
- **Verdict:** adopt nothing.
- **Reason:**
  - Only Claude models are run here. Last 14 days: Opus 5.5 58,147 assistant turns, Fable 5.2 1,343,
    Sonnet 5.5 539, Haiku 5.5 4. No open-model runtime is installed.
  - `get_model_harness` fetches an unpinned `install.sh` from api.loreto.io and pipes it to `sh -s`, with
    no checksum or preview. Its README says nothing runs from the network. This breaks the
    downloaded-code rule.
  - The paid route sends code to Loreto's server and then to a model provider.
- **Kept as an idea:** a loop guard that blocks a third identical call with no edit between. 1,073 of
  32,991 tool calls (3.25%) were identical repeats, most of them deliberate waits. Measure real loops
  before proposing it.
- **Reconsider if:** an open-weight model is run locally. Then copy harness files by hand from
  loreto.io/harnesses, never through `get_model_harness`.

## 2026-11-30 — seo-me (shaheer-00/seo-me)
- **Source:** github.com/shaheer-00/seo-me, pinned at 42cbadd (committed 30 Nov). MIT, 2 stars, created
  27 Nov. Package scan: 0 hits in 84 text files. Read as data; not run. An SEO plugin for Claude Code and
  Codex: setup, audit, keywords, long articles and images, driven by 21 Python scripts that keep state in
  `seo-me/` in the site's repo.
- **Verdict:** adopt nothing.
- **Reason:**
  - A scheduled check already audits the sites from first-party data (Search Console, crawls). A second
    audit tool would report the same issues twice.
  - The article route writes waves of 2,000–12,000-word articles. That conflicts with the rule that
    public copy is owner-approved wording.
  - It writes state into each site repo, which the shared-checkout rules would then have to manage.
- **Kept:** its 20-item check list was sent to the existing SEO check to confirm coverage. llms.txt and
  IndexNow are a product decision for each site.
- **Feedback posted:** https://github.com/shaheer-00/seo-me/issues/1. Three points, from reading the
  code, not running it: `gen_robots.py` rebuilds robots.txt and drops existing rules, and its empty
  per-engine groups stop `*` rules applying to those bots; `audit.py` appends SVG `<title>` text to the
  page title; `reconcile.py` resets done steps to pending when offline.
- **Reconsider if:** a site starts a content program of long articles. Then trial the audit and keywords
  routes only, at local scope, after a fresh scan.

## 2026-11-29 — claude-ready (shifulegend/claude-ready)
- **Source:** github.com/shifulegend/claude-ready, pinned at 93d2354 (committed 28 Nov). MIT, 66 stars, 5
  commits, created 28 Nov. Package scan: 0 hits in 14 text files. Read as data; not run. One manual-only
  skill (`/claude-ready`, `disable-model-invocation: true`): it audits a repo's Claude config, asks 3–5
  questions, stops for approval, then merges a CLAUDE.md, path-scoped rules and a `settings.json`. The
  settings template denies `.env` reads, runs Prettier after edits and `tsc` in a Stop hook; the
  templates are pnpm/TypeScript.
- **Verdict:** adopt nothing.
- **Reason:**
  - The setup here is past its starting point: 12 of 15 main repos have a CLAUDE.md, 6 have
    `.claude/rules/`, and user-scope hooks are in place (measured 29 Nov).
  - `.env`: user settings have no `permissions.deny` entries. An existing hook covers Read and Bash for
    `.env`; whether a Read deny also stops shell reads was not checked. Corrected 29 Nov: the first
    wording said a Read deny would not stop `cat .env`, which was not checked.
  - A Stop-hook check suits a fast `tsc`, not the main project's test suites (about 10 s narrowest, 11
    min full).
  - It overlaps `/init`, `writing-for-agents` and the path-scoped rules trial. There is no pnpm project
    here.
- **Feedback posted:** https://github.com/shifulegend/claude-ready/issues/1. Two points: the settings
  templates deny `.env.*`, which matches `.env.example`, while the CLAUDE.md template points to
  `.env.example`; the Stop hook typechecks on every stop, including turns that changed nothing.
- **Noted, not a rule:** its 200-line flag found one CLAUDE.md at 771 lines. Moving its long notes into a
  knowledge bundle, as another project did, is the owner's call in that project.
- **Reconsider if:** a new JavaScript or TypeScript project starts with no Claude config.

## 2026-11-29 — kothar (ilien-dev/kothar)
- **Source:** github.com/ilien-dev/kothar, pinned at fa83b13 (committed 27 Nov). MIT, 3 stars, 24
  commits, created 19 Nov, plugin 0.6.2. Same author as sharur (rejected 18 Nov). Package scan: 0 hits in
  95 text files. Read as data; not run. No hooks, no MCP. A logo and brand-book skill: it writes 12–20
  ideas, draws each in SVG, renders them with headless Chrome at large size and 16 px, refines, then
  builds `assets/brand/` and an HTML brand book. At run time it loads opentype.js from cdnjs and font
  files from jsdelivr at `@latest` (unpinned).
- **Verdict:** adopt nothing.
- **Reason:**
  - It duplicates a brand-identity skill installed for one project on 23 Nov, which already made a draft
    identity there. logo-design-skill was rejected on 23 Nov for the same job.
  - Its trigger fires on any favicon or app-icon request, so it would catch the main project's app and
    browser-extension icon work.
  - Measured: 141 owner messages in 31 sessions mentioned a logo, favicon or brand in 30 days. 88 came
    before 23 Nov (a finished rebrand); since then 46 are in one design worktree.
- **Feedback posted:** https://github.com/ilien-dev/kothar/issues/22. Three points: fonts are fetched at
  `@latest` while it runs; step 8 writes into `assets/brand/` without checking what is already there; the
  trigger is broad and the evals test only positive cases.
- **Noted, not a rule:** draw the mark in one color first, then cut a separate 16 px version. Useful if
  the draft icon fails at 16 px.
- **Reconsider if:** the draft identity is rejected, or a new product needs an identity and the installed
  skill falls short. Then install at local scope in that project only, after a fresh scan at the
  then-current sha.

## 2026-11-29 — Four design-reference MCP servers (A1 Gallery, regards.design, Details.so and one other)
- **Source:** hosted remote-HTTP MCP servers, each with an account sign-in; pages read 29 Nov:
  a1.gallery/mcp, regards.design/agents, details.so/mcp and the fourth server's connect page. No local
  code to scan. The fourth is the owner's own product, judged on the same terms.
- **Verdict:** adopt none now.
- **Reason:**
  - The main project's look is fixed: its stylesheet is read-only, the dark palette is generated, and a
    design-review agent reviews each visible change. Outside references or pasted animated components
    pull against that.
  - The need is rare: in 30 days, 3 owner messages mentioned inspiration or a moodboard (30 Oct, 1 Nov)
    and 0 tool calls reached a design-gallery site. None of the four is installed.
  - Each needs an account and a settings change. Details has no free MCP access; regards' free quota is
    small.
- **Order if needed:** A1 first (free, license stated, measured type, color and spacing; keep its board
  writes off unless asked); the fourth for a static or JS site that wants motion (check its motion and
  license information first); then regards, then Details. Install at local scope in that one project
  only, never in the sensitive projects.
- **Reconsider if:** a new site or a redesign starts (a landing page, for example).

## 2026-11-28 — launchdesk-scan (Kioys/launchdesk-scan)
- **Source:** github.com/Kioys/launchdesk-scan, pinned at cda6620. MIT, 0 stars, created 28 Nov. Package
  scan: 0 hits in 8 text files. Read as data; not run. A one-file Node pre-launch scanner for client
  sites, about 20 regex rules (placeholders, keys, localhost and staging URLs, TODOs, missing alt text,
  `noindex`). A free funnel for a $49 skill pack.
- **Verdict:** adopt nothing.
- **Reason:** its rules, re-done on the main project with grep and perl (not re-run for this entry), find
  nothing real.
  - Missing alt text: 39 findings, 0 real. Its `<img>` match stops at the `->` inside Blade `{{ }}`; all
    39 have alt.
  - Localhost URLs: 5 blockers, 0 real; all are in PHP comments.
  - Placeholder text, TODOs and test keys: 0.
  - The checks that matter already exist: a hardcoded-domain smoke test, the package scan,
    `security-review` and the design review.
- **Feedback posted:** https://github.com/Kioys/launchdesk-scan/issues/1. Two points: Blade `<img>` tags
  are cut at `->` (39 false positives), and the localhost rule fires in comments and in Laravel `app/`
  code (5 false positives, all blockers). Corrected 28 Nov: the URL rules match inside comments in every
  file type, not only `.php`.
- **Reconsider if:** the owner starts delivering static or JavaScript client sites.

## 2026-11-28 — Fullproof Project Toolkit (swagatskalita092/fullproof-project-toolkit)
- **Source:** github.com/swagatskalita092/fullproof-project-toolkit, pinned at 9a047c8. MIT, 3 stars,
  created 19 Nov. Package scan: 0 hits in 42 text files. Read as data; nothing run. A method for building
  interview-ready portfolio projects: 13 short skills, an agent with Write, Edit, Bash and Task,
  templates and worked examples.
- **Verdict:** adopt nothing.
- **Reason:** most of it (idea bank, case study, résumé lines) is for a job seeker, not products for real
  users.
  - `verification-checklist` is covered by `superpowers:verification-before-completion`, the
    implementer's red run, CLAUDE.md's "report what you ran" rule and the `cmp` push check. It also uses
    the same "before declaring done" trigger, so the two would compete.
  - `adversarial-testing` is covered by stage 6's `DB::listen` race tests and `security-review`.
  - Its agent runs a whole build from one sentence, the opposite of the staged workflow here.
- **Noted, not a rule:** write the predicted result before running a race test, then the actual one.
  Mention it if a race test is ever found to have passed for the wrong reason.
- **Feedback posted:** https://github.com/swagatskalita092/fullproof-project-toolkit/issues/1. Three
  points: the agent leaves out the skill's gate before failure tests with real outside effects; the
  `verification-checklist` trigger matches almost every task; `check_repo.py` does not check
  `agent/*/AGENT.md`.
- **Reconsider if:** the owner starts a portfolio or teaching project, or wants a case-study write-up of
  a project for others.

## 2026-11-27 — mestrecs/skills (model router, Codex/Gemini sub-agents, cross-model review, PR merge queue)
- **Source:** github.com/mestrecs/skills, pinned at 525073f. MIT, 5 stars, created 24 Nov. Package scan:
  0 hits in 86 text files. Read as data; nothing run. Four skills: a PreToolUse model-routing hook on
  sub-agent calls (`JOB: search` goes to Haiku, `JOB: judgment` to Sonnet, Opus only on attempt 3; no JOB
  line is denied), Codex/Gemini sub-agents, cross-model review, and a parallel worktree PR merge queue.
- **Verdict:** adopt nothing.
- **Reason:** Codex and Gemini are not installed, cross-model review was rejected 17 Nov, and work lands
  by push to main, not PRs.
  - The router meets the Aptly entry's "Reconsider if" (12 Nov), so it was measured. It would override
    `subagents.md`'s Opus reviews for data, auth and money paths, and it denies any dispatch without a
    JOB line, which costs a retry. It would also need a hook and a settings change.
  - Measured, not re-run, and corrected 27 Nov: counted by each run's first-message timestamp, read-only
    general-purpose runs in the 7 days to the trial start cost $43 a week (Opus 23 runs $20, Sonnet 83
    runs $23), not the $322 first reported, which counted by file mtime. The verdict stands, and the case
    for any routing hook is weaker.
- **Done:** the 3 Dec readout also reports read-only general-purpose runs by model and cost against the
  corrected baseline.
- **Reconsider if:** the 3 Dec readout shows read-only dispatches still going to general-purpose despite
  the guidance; then a smaller warn-only hook, not this router.

## 2026-11-27 — 32 UI Design Styles (Spikesix/32-ui-design-styles)
- **Source:** github.com/Spikesix/32-ui-design-styles, pinned at c4dce74. 14 stars, created 26 Nov;
  license "Free Use, No Resale". Package scan: 0 hits in 102 text files. Read as data; nothing run. One
  skill, `ui-design-handbook`, built from a 94-page UI design handbook: 32 style profiles, 64 palettes,
  32 HTML examples and an offline token and contrast helper.
- **Verdict:** adopt nothing; keep it as a bookmark for a new site's visual direction.
- **Reason:** the live projects already have design systems (the main project's stylesheet is read-only
  by rule, and a design-review agent reviews every visible change).
  - Its trigger overlaps `frontend-design`, `better-interface`, the design-review agent and
    `artifact-design`, as in the dembrandt review.
  - Design skills ran only 16 times in 30 days (`frontend-design` 9). Not re-run.
- **Noted:** when a new site needs a look (a landing page, for example), read the matching style profile
  and HTML example from the repo at c4dce74. Style 23 "Organic / Humanist" is nearest the main project's.
- **Reconsider if:** a new product starts with no design system and `frontend-design` alone gives generic
  results.

## 2026-11-26 — osdlc `claude-pr` GitHub Action (osdlc/osdlc, packages/gh-actions/claude-pr)
- **Source:** github.com/osdlc/osdlc, pinned at 9327134. Apache-2.0 (the action folder also MIT), 3
  stars. Package scan on the folder: 0 hits in 7 text files. Read as data; nothing run. `@claude` in a PR
  comment answers or runs a plugin skill through `claude -p` with `ANTHROPIC_API_KEY`; `--apply` pushes
  edits from a second job.
- **Verdict:** adopt nothing; not a good use of API credits.
- **Reason:** PRs are hardly used here. In the 30 days to 26 Nov: one repo had 13, another 4, and four
  others 0, because work lands by push to main. The Laracraft verdict (3 Nov) still holds.
  - Stage 6 of the dev workflow already reviews before the push; a review after it would repeat that at
    API rates.
  - Key exposure: the craft plugin is installed at run time, unpinned, from a 0-star marketplace, and the
    agent has `Bash(node:*)` with the API key in its environment. Pinning the action does not pin the
    plugin.
  - Never on the sensitive projects.
- **If wanted anyway:** the official `anthropics/claude-code-action`, pinned to a commit, read-only tools
  and no `node`, only on the two repos that use PRs, with a monthly spend limit on the key.
- **Reconsider if:** a repo starts landing most of its work through PRs, or someone else starts sending
  PRs to the owner's repos.

## 2026-11-26 — Walshard AI Recall, `airecall` (vladcioaba/walshard-ai-recall)
- **Source:** github.com/vladcioaba/walshard-ai-recall, pinned at 460fa0b. MIT, 2 stars, created 23 Nov.
  Package scan: 1 hit (a key fixture in a test). Read as data; nothing run. A local finder and resumer
  for Claude Code, Copilot and Codex sessions, with search, cost stats and a careful localhost-only
  security model.
- **Verdict:** adopt nothing.
- **Reason:** the Desktop sidebar, `search_session_transcripts`, an existing session review and
  `claude-cost` already cover it, and it needs `npm install -g` plus a shell function in the shell
  profile.
  - Its pricing charges every cache write at the 5-minute rate (1.25 × input). In the 7 days to 26 Nov,
    75% of the cache writes here (382M of 511M) were 1-hour writes at 2 × input, so it would show about
    $150 a week (13%) less than the real cost. Measured, not re-run.
- **Feedback posted:** https://github.com/vladcioaba/walshard-ai-recall/issues/1, asking for 1-hour cache
  writes to be priced at 2 × input.
- **Reconsider if:** Codex or Copilot joins the setup and a view across tools is wanted.

## 2026-11-26 — "Recover from auto-compaction thrashing by reducing input size" (r/ClaudeWorkflows, summary of r/ClaudeCode 1xyer2z)
- **Source:** a summary of the post, read as data. When a big file or tool output fills the context,
  auto-compaction can fire again and again; read less (count with grep, or let a sub-agent read), then
  `/compact <what to keep>`, or save findings and `/clear`. Its evidence is one session with a forced
  100k window and a synthetic log.
- **Verdict:** adopt nothing; the problem does not occur here.
- **Reason (30 days, measured, not re-run):** 867 compactions (518 auto, 349 manual), median 267k before
  compacting. Of 324 auto compactions that came straight after another, 0 had 20 or fewer turns in
  between. 0 "could not be reduced" errors.
  - Reading less, focused compaction and saving before `/clear` are already covered: the
    measure-before-you-allocate rule, a context-size reminder, the 18 Nov and 20 Nov compaction reviews,
    and the read-only sub-agent trial.
- **Reconsider if:** a recount shows any auto compaction within 5 turns of the last one, or a "could not
  be reduced" error appears.

## 2026-11-26 — "Orchestrating orchestrators" (Bas Nijholt, nijho.lt, 23 Nov)
- **Source:** https://www.nijho.lt/post/orchestrating-orchestrators/, read as data. One chat thread per
  task and worktree, a parent agent handing work to minimal sub-agents, reviews by two or three other
  model families, and a Needs you / Working / Later / Done view.
- **Verdict:** adopt nothing from the post; one measured finding proposed as a trial.
- **Reason:** what it recommends is already decided here.
  - Review by another model family: rejected 17 Nov. An orchestrator over sessions: rejected 14 Nov and 2
    Nov. The TDD skill is installed and required.
  - Merging without reading the diff conflicts with the verification rules here.
- **Measured (7 days to 26 Nov, not re-run):** general-purpose sub-agents start at about 59k tokens and
  Explore at 17.5k; two narrow review agents at 12–15k. 814 general-purpose runs wrote 29M cache tokens
  at start (5.7% of the week's 512M), and 618 of them never called Edit, Write or NotebookEdit. Ceiling:
  about $14 a week.
  - **Corrected 27 Nov:** those counts picked runs by file mtime, which took in runs from months back.
    Counted by each run's first-message timestamp, the 7 days to the trial start (26 Nov 11:18 UTC) give
    124 general-purpose runs (not 814), 106 with no edits (not 618), 4.7M tokens written at start (not
    29M); Explore 18 runs; missing-tool signs 0. The 5.7% share and $14 ceiling came from the wrong
    counts and are smaller; not recomputed. The verdict stands.
- **Trial:** running until 3 Dec 2026, as a line in `subagents.md`. Originally: send read-only dispatches
  to `Explore` or a narrow-tools agent type, not general-purpose; read out after 7 days (general-purpose
  runs with no edits, start-up cache writes, and failures from a missing tool); then the line goes.
- **Noted, not proposed:** a fresh reviewer for each fix round. Check how the dev workflow's review stage
  re-reviews first.
- **Reconsider if:** a second model family is installed; then read baspowers `consulting-cross-model`
  (not read, not pinned).

## 2026-11-26 — Harness Audit Kit (nesaminua/claude-code-harness-audit-kit)
- **Source:** github.com/nesaminua/claude-code-harness-audit-kit, pinned at 772c52f. MIT, 1 star, created
  25 Nov. Package scan: 1 hit (a private-key test fixture). Read as data; nothing run. A SessionStart
  hook runs a daily audit of yesterday's transcripts with 13 detectors and queues ids and counts for the
  next session; `install.js` edits settings.json.
- **Verdict:** adopt nothing.
- **Reason:** its main signals are already near zero here (30 days, measured, not re-run).
  - 922 hook refusals. The identical call sent again right after a refusal: 8 of 876 (0.9%); the author's
    own rate is 40–51%. Override flag on the next call: 1.
  - Refusals repeated 3+ times in one transcript are a workflow hook's intended refusals (16
    transcripts), not a misfiring hook.
  - Existing scheduled reviews already scan; installing it adds a hook and edits settings.json for no
    measured gain.
- **Noted, not proposed:** judge a fix by hits per exposed session, before and after. Use it by hand the
  next time a hook or rule is changed to fix a repeat problem.
- **Feedback posted:** https://github.com/nesaminua/claude-code-harness-audit-kit/issues/1. Two
  false-positive sources: refusals without `[script]` all become hook "PreToolUse:Bash", and sandbox off
  on the next call counts as a bypass.
- **Reconsider if:** the identical-retry rate after a refusal goes above 5%, or a real bypass is found.

## 2026-11-25 — "Top 50 Claude Skills" (infographic)
- **Source:** a picture with garbled names, repeated numbers and cut-off URLs; only the items not
  reviewed before. Each repo was matched by name (a best reading), pinned and package-scanned (hits only
  in three test files), then read as data; nothing run.
- **Verdict:** adopt nothing.
- **Reason:** need was counted by keyword in 8,624 owner prompts over 60 days, so a need put in other
  words is missed.
  - obra/superpowers-lab @51111f7: `finding-duplicate-functions` is the closest fit, but a plan check and
    `simplify` already look for that, and its extractor defaults to TypeScript and JavaScript.
  - yusufkaraaslan/Skill_Seekers @15a67e3 (docs sites into skills), omkamal/pypict-claude-skill @fbda212
    (pairwise tests) and jthack/ffuf_claude_skill @50fd4af (web fuzzing, no license): no prompts asked
    for them.
  - lackeyjb/playwright-skill @dd47a6a: another browser driver with a Chromium download; two browsers are
    already here.
  - michalparkola/tapestry-skills @80e1dc5 and smerchek/claude-epub-skill @7c07230: the YouTube and EPUB
    prompts (5 each) are product work in the main project.
  - alonw0/web-asset-generator @c6d56dc: og-images is installed for one project and its icon is on main.
  - GowayLee/cchooks @532c6e6 (Python) and beyondcode/claude-hooks-sdk @c37a85a (PHP): hook SDKs; the
    hooks here are plain scripts.
  - ctoth/claudio @587dd0e and dazuiba/CCNotify @add20f8: sounds and toasts by hook; the desktop app
    notifies.
  - fcakyon/claude-codex-settings @d13612e: 127 skills and hooks in one set; too broad to install.
  - bartolli/claude-code-typescript-hooks @43a5b4e: checks on every edit. One project has those scripts,
    and 1 of its 468 commits in 60 days names them.
  - ComposioHQ/awesome-claude-skills @be2a406: items 29–50 cite it, but none of the 20 names searched is
    a skill there (832 of its 864 are connector wrappers). Its content, invoice and file skills are
    personal filing.
  - "Craltont Research", "Claude" (26) and "Claude Discord Notifier" matched nothing sure.
- **Reconsider if:**
  - two fixes in a month trace to a duplicated helper in the main project. Then a one-off audit by that
    method with a PHP extractor built here, not the plugin.
  - Skill Seekers: the owner wants a skill built from a vendor's docs site.

## 2026-11-25 — nonhuman (nagisanzenin/nonhuman)
- **Source:** github.com/nagisanzenin/nonhuman, pinned at cfc6747. MIT, 9 stars, created 24 Nov. Package
  scan: 0 hits in 184 text files. Read as data; nothing run. One coding skill of about 700 tokens, no
  hooks or MCP. Same family as Ponytail (10 Nov) and Chisle (13 Nov).
- **Verdict:** adopt nothing.
- **Reason:**
  - Its own pre-registered Opus 5.5 result is 0.82 of the cost on 16 tasks, one run per arm, all
    resolved. It is against a bare model and Python only; better evidence than Ponytail's or Chisle's.
  - Batching, narrow tests, reuse first and short replies are already in the main project's CLAUDE.md,
    the Scope section, stage-6 `simplify` and the Concise style.
  - One test per task at most, no comments, and a three-line reply conflict with test-driven development,
    with the main project's comments that record why, and with the reporting rule.
  - Measured over 7 days (16,485 requests, $1,135): single read-only requests straight after another are
    16.0%, a cache-read ceiling of $61 (5.4%); where the second names nothing new from the first, $20
    (1.8%). Rough both ways.
  - The written batching rule does not show: in main sessions the one project that has it is at 10.3% and
    the other projects at 11.0% (they differ in other ways too). Another copy is unlikely to move it.
- **Noted, not proposed:** verify against the codebase's own fixtures, never a hand-made stand-in. Stage
  6's real-run check covers most of it.
- **Reconsider if:**
  - it publishes a run on top of a CLAUDE.md with TDD, with a second model at parity.
  - subagent spend passes half of a week's total. Then one batching line in `implementer.md` and the
    Explore brief.
- **Feedback posted:** nagisanzenin/nonhuman issue 1 (the published scripts do not match the published
  data; the headline reproduces at 0.816).
## 2026-11-25 — ai-dev-toolkit (uveshm003/ai-dev-toolkit)

- **Source:** github.com/uveshm003/ai-dev-toolkit, pinned at bd2c985. CC0-1.0, 13 stars, created 18 Nov.
  `scan-package.py`: 0 hits in 4 text files. Read as data; nothing run. A catalog README linking 82
  repos, with no skill of its own.
- **Verdict:** nothing to adopt.
- **Reason:**
  - About 18 of its entries were already reviewed under their own names; 11 more match earlier reviews
    only by a generic name.
  - Its advice (don't install everything, scan first) is already the rule here. Its installs
    (`npx skills add -g`, `curl | bash`, unpinned `@latest`) go against pinned, project-first installs.
  - It measures nothing itself. The rest (Flutter, Kubernetes, React, PR Actions, careers, courses) fits
    no project.
- **Seen in the catalog only, not reviewed:**
  - microsoft/TokenEconomizer: its saving is the authors' own SWE-Bench figure. Its loop guard has
    little to catch: in 30 days and 202,746 tool results the identical call failed twice running 41
    times and three times running 0 (reworded retries not counted). Its tool pruning overlaps deferred
    tools. It adds hooks and extra model calls.
  - GoogleChrome/modern-web-guidance: the best fit for the main Laravel project, but 1 page fix in 1,934
    commits matched, by subject lines only. Sends search queries to Google unless `DISABLE_TELEMETRY=1`
    (per the catalog).
  - backnotprop/plannotator: plan comments in a browser page. The owner approves in chat, and shared
    links can upload the plan.
  - microsoft/playwright-cli and ChromeDevTools/chrome-devtools-mcp: two browsers are already here, and
    neither tool drives real Safari, the recorded need.
- **Reconsider if:**
  - modern-web-guidance: the main Laravel project starts on popovers, anchor positioning, container
    queries or view transitions. Then a separate pinned review, telemetry off, local scope.
  - TokenEconomizer: the cost re-measure shows tool definitions or repeated repo discovery as a large
    share. Then a separate pinned review, its hooks read first.

## 2026-11-25 — Repository handoffs and review gates for a stateless asset-making agent (r/ClaudeCode 1xyxkz2)

- **Source:** an r/ClaudeWorkflows summary. Reddit refused automated reading, so only the summary was
  judged; there is no repository or measured result to check. Overlaps the handoff documents rejected on
  2, 3, 4 and 6 Nov and the decision files rejected on 4, 7, 11 and 20 Nov.
- **Verdict:** nothing to adopt.
- **Reason:**
  - Routing document and repo-wide rules: the main project's `docs/knowledge/index.md` and CLAUDE.md,
    both held by tests; CLAUDE.md elsewhere.
  - Owned documents and references: one concept per file (main project); another project's design and
    brand documents; the design critic's "Looks wrong, is right" list.
  - Independent review and human verdict: a design critic agent, read-only and given no verdict of ours;
    the owner at stages 2 and 7.
  - The asset part does not apply: no project makes 3D models or game art in code.
- **Noted, not proposed:** a blind lineup (put new work among approved pieces and ask a reviewer to pick
  the odd one out). In the 18 critic reports that could be parsed there were 0 `fit` findings, and none
  of the 15 with a "needs" list asked for a comparison screen. That neither shows a gap nor rules one
  out.
- **Reconsider if:**
  - the owner corrects a screen for not matching the rest after a critic "ship" or "polish". Then add
    one unchanged sibling screen, unlabelled, to the critic's brief.
  - a project starts making sets of art (illustrations, icons, models).

## 2026-11-25 — Nine design and media skills (list pasted by the owner)

- **Source:** Remocn/remocn @ac1e408, samber/cc-skills (frontend-design-deslop) @50a3383,
  frankxai/awesome-motion-design-agent-skills @e7dc6e2, Devesh-Shirsath/spotkit @f9b6a61,
  Moddingflow/better-design @c373ad7, arvindrk/extract-design-system @1873741,
  kaankiziltug/logo-design-skill @e9eaddc, jakubkrehel/make-interfaces-feel-better @6d9f2f1,
  Akxan/ppt-agent-skill @e2f97f4. Each was pinned and put through `scan-package.py` (0 hits in eight;
  remocn's 7,457 files gave hits in test and registry code and a docs example). Main skill files read as
  data; none of it was ever run.
- **Verdict:** adopt nothing.
- **Reason:** each overlaps something installed, or answers a need the owner's prompts show 0–2 times in
  60 days.
  - remocn: makes Remotion videos; no project uses Remotion. Its plugin adds a remote MCP server, and
    Remotion needs a paid licence above three people (per the list).
  - cc-skills: frontend-design-deslop overlaps `frontend-design` and fires on any frontend work. Reading
    the project's design document first is already the practice. `site-launch-checklist` is mostly
    marketing and French law.
  - awesome-motion: five short skills; the design critic and better-interface cover motion. Prompts
    naming motion: one each in three projects.
  - spotkit: SVG feature illustrations with a checker. Two prompts for such art, both in one project.
  - better-design: deals a random art direction when there is no design system; every project has one.
  - extract-design-system: runs an npm package through `npx` plus a Chromium download. No prompt asked
    to copy a site's look.
  - logo-design-skill: the same job as brand-identity, which already made one project's identity.
  - make-interfaces-feel-better: fixed generic values that conflict with the main project's tokens, the
    reason the same author's `better-*` skills were kept out on 21 Nov.
  - ppt-agent: Chinese-first; researches the web and generates pictures per slide. The pptx skill, the
    other deck tools here and the Slides type cover decks without sending content out.
- **Noted, not proposed:**
  - better-design's `check_layout.py` measures uneven gaps, misalignment, overflow and overlap from a
    DOM dump, and `motion_probe.mjs` checks press and focus feedback. The main project's suite cannot
    see geometry, but only about 6 of 1,934 of its commits in 60 days fix a layout position. The
    stillhunter trial in the same stage has no runs yet.
  - awesome-motion's probe list (interrupt a transition midway, press repeatedly, check the final state)
    is worth typing into a stillhunter run when the change animates. No rule added.
  - og-images (installed 23 Nov for one project) was waiting for an icon; the icon and logo are on its
    main now, so it can be used.
- **Reconsider if:**
  - better-design's scripts: a layout fix ships in three commits after a critic "ship" verdict. Then run
    `check_layout.py` read-only on those pages.
  - remocn: the owner wants a launch video for that project. Check Remotion's licence first.
  - spotkit: a project needs a set of empty-state illustrations.

## 2026-11-24 — Claude Ship, /ship and /steward (claude.com article, 2026-11-23)

- **Source:** the claude.com article and the code.claude.com docs (read through web-fetch agents, partly
  as summaries). Nothing run. Hosted Code Review, PR Steward and Approvals, plus the local `/ship` and
  `/steward` commands (Claude Code 2.1.330+).
- **Verdict:** rejected, nothing to adopt.
- **Reason:**
  - The hosted service is for Team and Enterprise plans and works on GitHub PRs;
    work here is pushed to main (the main project: 14 PRs against 1,990 commits in 60 days).
  - Local `/ship` on the default branch commits every uncommitted file on a new branch and switches the
    checkout, with no confirmation. That breaks "Nothing moves main" and takes a peer session's files.
  - Per the docs, PreToolUse hooks do not run on the git and gh commands it runs itself, so the commit
    gate hook here does not see its commit; its watch sets `core.hooksPath=/dev/null`, so git hooks do
    not run. Secrets are spotted by filename only.
  - Stage 6 already runs `code-review`, `simplify` and `security-review` before the push.
- **Done (2026-11-24):** `ship-local` and `steward` set to `off` under `skillOverrides` in user
  settings, two lines and nothing else (compared with the copy taken before the edit). New-session check
  (24 Nov, desktop 2.1.330 binary, headless in an empty folder): with the setting, 65 skills and 101
  commands, neither listed; control with both turned on, 67 and 103, both listed. Not checked: sessions
  already open, and the 2.1.319 CLI on PATH. Undo: delete the two lines.
- **Noted, not proposed:** local `/code-review` does not read `REVIEW.md`, so review rules stay in
  CLAUDE.md. Side finding: `skillOverrides` does not hide plugin skills. The skills docs say so (read
  through a summary), and the same headless run still listed 7 `data:*` and both
  `cowork-plugin-management:*` skills that user settings mark "off".
- **Reconsider if:** a repo moves to PRs with required checks, or the owner joins a Team plan.

## 2026-11-23 — claude-code-og-image-skill (abdiraimov-otabek/claude-code-og-image-skill)

- **Source:** github.com/abdiraimov-otabek/claude-code-og-image-skill, pinned at
  be5678fc310270ff03a8c8caac47449f65b6700d. MIT, 9 stars, 9 commits, created 19 Nov; same author as
  dashboard-design-skill (rejected 10 Nov). `scan-package.py`: 0 hits in 19 text files; read as data
  only, never run. One skill, `og-images`, that renders link previews (1200×630), Product Hunt slides
  and an X header from real UI captures, behind a strict render guard: contrast against the real pixels,
  minimum cap height, safe zones, font fallback, and copy that must match the site.
- **Verdict:** nothing to adopt in the workflow; installed for one project only, as a one-off.
- **Reason:**
  - Fit: it complements brand-identity for that project's launch images, once the icon exists
    (brand-identity first). Another project already has its share images.
  - Step 5.5 tells Claude to end each task promoting the author's paid kit, the same objection as
    dashboard-design-skill; it must be removed or ignored.
  - Its capture helpers are Mac-first; a browser target would be captured in the browser instead.
  - It downloads Playwright and Chromium (about 150 MB) into its folder.
  - It is 4 days old.
- **Installed (2026-11-23):** og-images@og-images at local scope in that project
  (`.claude/settings.local.json`, git-ignored), as brand-identity. `installed_plugins.json` records
  be5678f, the reviewed commit; its `skills/` matches the scanned tarball. Playwright and Chromium
  download on first run. Ignore the Step 5.5 promotion line. Run it after brand-identity's icon exists;
  keep `launch-assets/` out of git except the final PNGs.
- **Reconsider if:** another product launch needs link previews from real UI.

## 2026-11-23 — styleseed (bitjaru/styleseed)

- **Source:** github.com/bitjaru/styleseed, pinned at b55c7d9ee6d163cf148822f1bc77ad507adf48ae (pushed
  23 Nov). MIT, 1,042 stars, plugin 5.0.0. `scan-package.py`: 0 hits in 1,120 text files; read as data
  only, never run. One skill that routes to 22 internal design workflows (build, audit, tokens, a11y and
  others), with a per-project `.styleseed/` registry; no hooks or MCP. Unlike tastemaker, it preserves
  the project's approved design choices.
- **Verdict:** rejected.
- **Reason:**
  - Its `.styleseed/` registry compiles a second rule store per project, beside the main project's
    knowledge bundle and another project's tested `docs/design.md`. Two stores would drift.
  - A required update preflight calls styleseed-demo.vercel.app and GitHub at the first workflow of each
    session and urges updating; the repo was pushed the day of review.
  - Its marketplace source is `./`, so an install copies the whole 110 MB repo for a 1.4 MB skill.
  - Overlap: `better-interface` and the design critic for review and audit, brand-identity for tokens in
    one project, `frontend-design` for direction, the stillhunter trial and stage 5 screenshots for
    rendered checks.
- **Noted, not proposed:** its contract lines (preserve approved design choices; a score is not
  acceptance; audits do not authorise edits; record only checks that ran) already hold here.
- **Reconsider if:** a new React and Tailwind project starts with no design rules of its own and the
  update preflight can be pinned off. Then install it for that project only.

## 2026-11-23 — tastemaker (codeswithroh/tastemaker)

- **Source:** github.com/codeswithroh/tastemaker, pinned at 792a28a820ec4e9159ef8621c21a6c88528bbf2e.
  MIT, 595 stars, no push since 11 Oct. `scan-package.py`: 0 hits in 189 text files; read as data only,
  never run. One anti-slop UI skill (about 52,600 words with references), no hooks or MCP.
- **Verdict:** rejected.
- **Reason:**
  - Same class as taste-skill, Hallmark, impeccable and form-and-force, rejected because they set the
    design instead of following the project's system.
  - Its "structural-variety engine" makes each build differ from the last; two projects here hold a
    fixed design system under tests.
  - Its trigger fires on nearly all UI work ("even if the user doesn't say design"), competing with
    `frontend-design`, `better-interface` and the design critic.
  - It keeps a user-scope taste profile in a folder in the home directory, outside tracked docs (the
    behavior-map objection).
  - Its palette and asset steps overlap brand-identity, installed for one project; it fetches photos and
    icons from third parties during builds.
- **Noted, not proposed:** its style-lock file is what the design-system documents in two projects here
  already do.
- **Reconsider if:** never as installed. A one-off page with no design system could borrow its palette
  contrast matrix; brand-identity covers that for the project it is installed in.

## 2026-11-23 — dembrandt-skills (dembrandt/dembrandt-skills)

- **Source:** github.com/dembrandt/dembrandt-skills, pinned at 905b7a54a8bacb64bb62e8432e14c26510f57576.
  MIT, 222 stars, plugin 0.3.45. `scan-package.py`: 0 hits in 104 text files; read as data only, never
  run. 45 UX and design-system skills, an orchestrator skill that routes design-review requests through
  them, and an MCP server that extracts tokens from a live site.
- **Verdict:** rejected.
- **Reason:**
  - Standing cost: 45 skill descriptions, about 1,750 tokens, load into every session where it is on.
  - Routing collision: its orchestrator claims "design review", "review my ui" and "ui audit", which
    already go to `better-interface`, the design critic and `frontend-design`.
  - Rules already exist per project: the main project's knowledge bundle and another's
    `docs/design.md`, each rule with its reason and held by tests. Generic guidance would compete with
    them.
  - Its MCP server runs `npx -y dembrandt@0.39.2` on every start, unscanned; its `extract-design` skill
    requires 0.40.0 or later, so its main use may fail on the pinned version.
- **Noted, not proposed:** single skill bodies (for example form design, or status colours and errors)
  can be read as reference when writing a project's own rule, without installing.
- **Reconsider if:** a project needs design rules it does not yet have. Then copy one or two relevant
  skill bodies into that project's own docs, rather than install the plugin.

## 2026-11-23 — brand-identity-skill (fatihaydost/brand-identity-skill)

- **Source:** github.com/fatihaydost/brand-identity-skill, pinned at
  af7ba40fe067b8b4aaeb2af90ed6c8996d014791. MIT, 451 stars, plugin 1.1.1. `scan-package.py`: 0 hits in
  331 text files; read as data only, never run. A domain skill (no hooks, no MCP) that designs logo,
  type and palette together, measures them (WCAG contrast, colour-blindness, glyph coverage, font
  licences, 16 px renders) and delivers a guidelines kit.
- **Verdict:** rejected, nothing to adopt.
- **Reason:**
  - Need: in 60 days, 23 of 27 brand prompts were about a rebrand that is finished; the rest are
    clean-up.
  - Overlap: the main project's palette is fixed; the design critic and `/interface-review` judge
    screens; `frontend-design` covers new UI direction.
  - Cost: it needs `uv` (not installed) and native wheels, and once installed its description loads in
    every session.
- **Reconsider if:** a new project needs an identity from scratch, or the owner wants an outside audit
  of an existing identity. Then install it for that project only, after a fresh scan at the then-current
  sha.
- **Update (2026-11-23):** the reconsider-if came true: one project needs a logo, favicon and social
  card, with its existing palette tokens held fixed. Installed brand-identity@brand-identity-skill 1.1.1
  at local scope in that project only (`.claude/settings.local.json`, git-ignored), plus `uv` 0.13.9
  from Homebrew. The installed files match the scanned af7ba40 copy; a fresh `scan-package.py` found 0
  hits; no hooks or MCP.

## 2026-11-23 — stillhunter (stillhunter/stillhunter)

- **Source:** npm package stillhunter 0.2.5 (benchmark packed at commit 5766089). `scan-package.py`: 0
  hits; read as data only, never run. A Claude Code plugin that hunts a web change's bugs in a real
  browser through playwright-core and reports only bugs reproduced twice from a fresh start; `keep` and
  `replay` save and rerun probes.
- **Verdict:** trial approved and running. Nothing adopted as a workflow step until the readout.
- **Reason:**
  - Its own benchmark (its apps, its judge, small samples): 18/18 recall and 95% precision, 0.26 false
    alarms per run against 3.37 for Claude with Playwright MCP, at about 2.5x the price ($1.55) and 3x
    the time (11 min). The false-alarm gap is the real result; the recall gap rests on one bug.
  - It fits the main project's "a control can render and do nothing" gap: about 6 of its last 49 bugs
    are flow behaviour a browser hunt could catch. The design critic and `/interface-review` judge the
    look and the diff but click through nothing.
  - Costs to fit: Node 22.22+ is needed (Homebrew node is 20.20.2); its PreToolUse hooks start node on
    every Edit, Bash and Read, so enable it for that project only; sign-in must use the development
    login; `.stillhunter/` stays untracked under the no-JS-toolchain rule.
- **Trial:** the next 3 changes in that project that alter a click, keypress or navigation get
  `/stillhunter:hunt` before the design critic (a line in `dev-workflow.md`, removed at readout). Keep
  it if it finds at least one real behaviour bug nothing else caught, with no more than one false alarm;
  otherwise drop it and revert the plugin enable. Set up with JS suites and CI on Node 24, the plugin
  enabled in that project's `.claude/settings.json` only.
- **Reconsider if:** the trial is declined and a behaviour bug of that kind reaches production from a
  change whose tests and screenshots passed.

## 2026-11-23 — Keep an agent fleet aligned with bounded direction and holdout checks (r/ClaudeCode 1xvcca1)

- **Source:** an r/ClaudeWorkflows summary of an r/ClaudeCode post ("How I run my agent fleet to build
  my product"). No code; self-reported results.
- **Verdict:** rejected, nothing to adopt.
- **Reason:**
  - All 8 steps map to parts already here: role sessions that own one outcome; bounded subagent briefs;
    `dev-workflow.md` and `subagents.md` under word caps held by a check script; `CHANGELOG.md` and
    `REVIEWED.md` as append-only history; SendMessage to the session that owns the work; red runs quoted
    in fix commits; `systematic-debugging` and the monthly architecture scan.
  - Turn-budget hook near the 20th tool call: in 7 days, 7,701 main-session turns with tools had a
    median of 5 calls (p95 32); 11.2% passed 20, mostly build turns that need them. Hooks that fire on
    every turn were rejected on 15 and 21 Nov.
- **Noted, not proposed:**
  - 31 of 49 bug issues in the main project have no `cause:` label, so recurrence cannot be counted for
    most; the same gap an earlier audit reported.
  - Workflow verdicts are mostly measured on one project alone; reading a change's effect in one other
    active project would guard against fitting the workflow to that one. No harm recorded.
- **Reconsider if:** turns over 20 tool calls pass about 20% and are seen to wander, or two role
  sessions are seen working from conflicting directions (then a short shared direction file).

## 2026-11-23 — behavior-map (mos-ks/behavior-map)

- **Source:** github.com/mos-ks/behavior-map, pinned at 9f1a28112ab6ee2dca6c0bfce93fd68f50813ae4. MIT, 6
  stars, 4 commits, last pushed 13 Nov. `scan-package.py`: 0 hits in 50 text files; read as data only,
  never run. One rule per file, mined from the user's prompts by `claude -p`, compiled into the
  user-scope CLAUDE.md and other targets, with a correction detector and GitHub sync.
- **Verdict:** rejected.
- **Reason:**
  - It installs into the user-scope CLAUDE.md, which is absent here on purpose: instructions live in
    tracked files that projects cite (7 and 8 Nov verdicts; dotfactory, 22 Nov).
  - Its bootstrap reads prompts from every project, quotes them as rule evidence, and `sync.py` pushes
    the map to GitHub. Regex blanking does not remove names or other sensitive details.
  - It would be a second writer of cross-project rules beside the existing one.
  - Its correction detector, run on the prompts here with a local script: of 6,728 short owner prompts
    in 14 days, 288 flagged; on a 15-hit sample, about 2 were standing instructions (roughly 15%
    precision).
- **Noted, not proposed:** counting a recorded rule broken again is a signal that is lacking here;
  memory records a correction once. A stricter matcher is untested.
- **Reconsider if:** the owner notices repeating the same correction across sessions. Then grep the
  owner's prompts for that correction's words first, rather than install a general detector.

## 2026-11-23 — lean-coding-agent (aloilor/lean-coding-agent)

- **Source:** github.com/aloilor/lean-coding-agent, pinned at 118dd18a0894193432d3fafbf6840f8ecbce540a.
  MIT, 5 stars, created 6 Nov. `scan-package.py`: 0 hits in 115 text files; read as data only, never
  run. A workflow kit for Codex and Claude Code: five subagents, five workflows (plan, test-first
  implement, independent review loop), per-topic conventions, lessons, and five third-party skills. Opus
  plans and reviews; Haiku implements.
- **Verdict:** rejected.
- **Reason:**
  - Its setup replaces `AGENTS.md` and `CLAUDE.md` on every run. That alone disqualifies it: the main
    project's CLAUDE.md holds the always-loaded data-safety rules.
  - Plan, test-first implement and fresh-context review: dev-workflow stages 2–6 already do this.
  - Stop after three failed fixes: `superpowers:systematic-debugging` already says so.
  - Per-topic conventions: the main project's knowledge bundle. Lessons: auto memory and bundle traps.
  - Install: unpinned `npx skills@latest`, plus five third-party skills refreshed by
    `npx skills update`.
- **Noted, not proposed:** over 14 days, 394 implementer runs: 236 on Sonnet and 158 on Opus, although
  `implementer.md` pins `model: opus`. Actual cost $1,310; at equal tokens all-Sonnet would be $796 and
  all-Haiku $284. Whether the pin should match practice, and whether to trial Haiku on planned tasks
  with red tests, are the owner's decisions.
- **Reconsider if:** never as an install into a project with its own CLAUDE.md. The model-tier question
  stands on its own.

## 2026-11-22 — Codex Pacer v4.6.2 (RyanZhangNTU/codex-pacer)

- **Source:** github.com/RyanZhangNTU/codex-pacer, tag v4.6.2 (tag object 3f7cc60) at commit
  8fa3ccf9a17e0a6a7fc8ac13291152c971908b99, released 21 Nov. MIT, 187 stars, Swift. `scan-package.py`: 2
  hits, both a sanitiser regex that removes bidi controls (benign). Release binaries not downloaded;
  read as data only, never run. A macOS/Windows notch app showing tasks and quota for Codex, Claude Code
  and others.
- **Verdict:** rejected.
- **Reason:**
  - Settings and hooks: its Claude module writes the user's Claude `settings.json` itself, adding hooks
    on about 17 events (including `PreToolUse`, `PermissionRequest` and `UserPromptSubmit`), wrapping
    `statusLine` and setting OTLP variables, and re-installs hooks after removal. Here, settings and
    hook changes need the owner's yes in chat.
  - Cost: a hook process before and after every tool call, in every project.
  - Credentials: it reads the Claude Code OAuth token and sends it to a private, version-sensitive
    Anthropic usage endpoint on a timer.
  - Need: the desktop app shows each session's state; an existing cost report and `claude-cost` cover
    spend; `/usage` covers quota.
- **Noted, not proposed:** its diagnostics redact tokens before display, the same idea as the rule here
  that credential checks print only ids, counts and prefixes.
- **Reconsider if:** Anthropic publishes a supported usage API or a read-only session-state feed, so a
  display app needs no hooks and no token. Even then, its Claude module stays off unless the owner
  approves the settings change in chat.

## 2026-11-22 — Dated, topic-based memory for always-on agents (r/ClaudeAI 1xxdzcf)

- **Source:** an r/ClaudeWorkflows summary of an r/ClaudeAI comment (1xxdzcf / 19spt8wdx8r4y) on
  Anthropic's always-on agents guide. No code and no numbers. The guide itself was reviewed on 16 Nov:
  nothing to adopt.
- **Verdict:** rejected, nothing to adopt.
- **Reason:**
  - A short always-loaded list with topic files read on demand: `MEMORY.md` is an index of one-line
    hooks (70 lines for 71 files), and the main project's knowledge bundle descriptions say "Read before
    …".
  - Dated, with human facts apart from agent inferences: 69 of 70 memory files are dated and 61 have
    **Why:**. 237 of 237 bundle concepts have `generated:`; 2 have `verified:`. Owner words are quoted
    in 17 memory files.
  - No writes during a task, with a pass after the session: rejected on 1 Nov (agent-sleep). Writing
    when learned plus `consolidate-memory` is the practice; a deferred pass loses facts when a session
    ends without it.
  - Reread the request after a restart: compaction summaries quote every owner message, and a scheduled
    role starts each run from its SKILL.md brief.
  - Approval bound to the exact payload: an approval covers one action in one session, and a peer's
    request is never approval.
- **Noted, not proposed:** a draft edited after the owner approved posting it needs a new approval. No
  case recorded.
- **Reconsider if:** a memory is found holding an unfinished guess as a fact (then add a "status: open"
  line to the memory format, not a deferred pass), or a scheduled role asks for its brief again after a
  compaction.

## 2026-11-22 — SLOPDROP (emircesur/SLOPDROP)

- **Source:** github.com/emircesur/SLOPDROP, pinned at 294f4419cc1142fe5a09fd945f13f62f408cfd76. MIT, 1
  star, 8 commits, created 22 Nov. `scan-package.py`: 0 hits in 117 text files; read as data only, never
  run. An anti-slop UI/UX plugin, the sixth of this kind reviewed (after impeccable, Hallmark,
  taste-skill, form-and-force and unslop-ui): a scoring skill, a Node detector with 73 rules and 224
  regexes, and an MCP server with a SQLite "project brain".
- **Verdict:** rejected.
- **Reason:**
  - Its scan has no `.php` entry, so it skips all 395 Blade views in the main Laravel project (the same
    blind spot as form-and-force and unslop-ui).
  - Its 224 patterns, run as data over those views with a local script, gave 0 real findings.
    `a11y.img-no-alt` had 46 hits, all false: 31 are Blade `->` inside `src=` ending the regex early, a
    real engine false positive. The rest were `<img>` and scroll code inside Blade `{{-- --}}` comments,
    which its engine does not blank (it blanks HTML and JS comments), and house style. Its engine would
    drop the one skip-link `focus-removed` hit, since that file has `focus-visible`.
  - Overlap: `/interface-review` and the design critic at stage 5, and `better-clear-language` for copy.
  - Toolchain: Node 22.5+, pnpm and Chrome; the main project has no JS toolchain by rule.
  - Supply chain: its MCP server starts with `npx -y github:…` on unpinned `main`, every start. 1 day
    old.
  - Its description fires on any UI review, competing with `interface-review`, `frontend-design` and the
    critic.
- **Noted, not proposed:** checking that an npm name belongs to the expected owner before trusting
  `npx`. Its recorded waivers match the critic's corrections tables.
- **Reconsider if:** a project with a React, Vue or plain HTML front end joins the workflow. Even then,
  run the detector from a clone pinned to a sha, without the MCP server.

## 2026-11-22 — skilldoctor (Dongdarealest/skilldoctor)

- **Source:** github.com/Dongdarealest/skilldoctor, pinned at 1a7488a120f88b7473d1ca7c89a476b30ca7b766.
  MIT, 1 star, 33 commits, created 22 Nov. One 686-line Python file plus tests. `scan-package.py`: 0
  hits in 14 text files; read as data only, never run. A CLI that audits installed SKILL.md files for
  validity, 10 security regexes, name and description conflicts, and token cost, with a quarantine move.
- **Verdict:** rejected, nothing to adopt.
- **Reason:**
  - Validity: of 19 user and project skills, 0 lack frontmatter, 0 have a name/folder mismatch and 0
    share a name.
  - Description overlap: the highest Jaccard pair is 0.56 (two browser skills), deliberate and
    disambiguated; its threshold is 0.75.
  - Security regexes match visible text that reading every file already catches; `scan-package.py`
    covers what a reader cannot see. Its warn rules would flag the safety rules here.
  - Token cost: it counts the whole SKILL.md as always-on, but only name and description load until a
    skill fires (19 descriptions, about 2.4k tokens). An existing check script and `/skill-doctor`
    already report cost.
  - Cross-host duplicates: plugins are namespaced; on the plugins folder it would report every cached
    plugin version as a conflict.
  - Quarantine: removing a skill is the owner's step.
- **Open:** nothing notices a skill changing after review; it has no hash or pinned record either.
- **Reconsider if:** user-scope skills pass about 40. Then a Jaccard check over descriptions only could
  join the existing check script.

## 2026-11-22 — boring-security (Aayan15728/boring-security)

- **Source:** github.com/Aayan15728/boring-security. Pinned at 63130745773d74806d46f75b978861138baf5c5a,
  MIT with a Cloudflare credit (GitHub reads NOASSERTION), 3 stars, 6 commits, created 17 Nov.
  `scan-package.py` hit 15 files, all expected (its own detector patterns, fake keys in its tests,
  hostile Unicode in tests of its sanitisers); read as data only. A whole-repo security audit plugin
  adapted from cloudflare/security-audit-skill, with a skeptic agent, 116 detector rules, 13 domain
  packs and a planted-bug bench.
- **Verdict:** rejected.
- **Reason:**
  - Overlap: cloudflare/security-audit-skill, the source of its method, was adopted on 1 Nov and is
    installed. It appears in 12 transcripts in 21 days.
  - Fit: its focus is JS (Next.js, Supabase, Stripe). PHP gets a route regex and 5 of 130 rule entries;
    the main project is Laravel.
  - Cost: a global PreToolUse hook spawns `node` before every write, Bash and MCP call in every session,
    to confine agents that run only during an audit.
  - Its PostToolUse secret warning duplicates a secret-printing guard hook already here.
  - It is 5 days old and installs through `npx`, or through an INSTALL.md section addressed to agents.
- **Noted, not proposed:** a skeptic that must not be the finder, and a planted-bug corpus with a recall
  number. Both are for the periodic `/security-audit` if it under-reports.
- **Reconsider if:** a periodic audit misses a vulnerability found later, or a Supabase dashboard
  project gets a public surface. Even then, adopt it without the global hooks.

## 2026-11-22 — dotfactory (gesposito/dotfactory)

- **Source:** github.com/gesposito/dotfactory. Pinned at 83afee14cad517f9cfb5e48ab4b5c86188ddd157, MIT,
  6 stars, one commit, created 21 Nov. `scan-package.py`: 0 hits in 29 text files; read as data only. A
  plugin with an untracked "brain" folder (preferences, tool and expert-session entries, projects); a
  SessionStart hook injects matching preferences and a tool index into every session; 4 skills write to
  the brain; a pane uses the early-access mods API.
- **Verdict:** rejected.
- **Reason:**
  - Preferences in every project: `dev-workflow.md` already does this, tracked and cited by every
    project. No untracked user-scope instructions (7 and 8 Nov verdicts).
  - Preferences keyed to a marker file: path-scoped rules and per-project CLAUDE.md already do this.
  - `remember` would be a second, untracked writer of cross-project rules beside the existing one.
  - Expert sessions: role sessions are already reached with SendMessage and ListAgents.
  - `new`: no project started in 14 days.
  - Risk: a 1-day-old package whose SessionStart hook injects text into every session, and a pane on an
    early-access API.
- **Noted, not proposed:** machine-wide traps and the role-session registry live only in one project's
  memory. The zsh traps are duplicated in another project (3 files each); two other projects have
  neither. The fix would be a tracked shared file in the workflow repo, cited from dev-workflow, once a
  miss outside the first project is recorded.
- **Reconsider if:** a session in another project repeats a recorded zsh, git or network trap, or fails
  to route work to a role session.

## 2026-11-21 — Verification rules in CLAUDE.md plus a bounded Stop hook (r/ClaudeCode 1xz8rkg)

- **Source:** an r/ClaudeWorkflows summary of an r/ClaudeCode post.
- **Verdict:** rejected.
- **Reason:**
  - The post fixes verification that lives in throwaway scripts and is never kept as tests. That problem
    is not seen here. Over 14 days in the main Laravel project, 303 of 312 commits that touch `app/`
    also change `tests/`, and so do 87 of 96 bug-fix commits.
  - In 7 days of transcripts there were 58 tinker runs and 11 `php -r` runs, mostly reading data.
  - A Stop hook was already rejected on 15 Nov (the test-integrity Stop hook entry). Bounding it with
    `stop_hook_active` does not change the cost: about 11 minutes of suite at each turn end, and
    parallel runs race.
  - Differential tests were rejected today (the test-oracle entry).
  - Property and speed tests have no recorded miss.
- **Noted, not proposed:** a planted-defect check suits a single high-risk test.
- **Reconsider if:** a project has a suite under 30 s, or more than 10% of commits that touch `app/` in
  14 days have no test change.

## 2026-11-21 — Reference implementation as a test oracle (r/ClaudeCode 1xzhwza)

- **Source:** an r/ClaudeWorkflows summary of an r/ClaudeCode post. A Java Amiga emulator, built in
  approved phases, then checked against outputs from WinUAE (a trusted emulator) until they match.
- **Verdict:** rejected.
- **Reason:**
  - Steps 1–4 and 7 are already in dev-workflow: stages 2–5, an implementer per task, test first, full
    suites.
  - Steps 5–6 need a trusted second implementation of the same behaviour, and no current project has
    one.
  - The main project's parsing work (134 of 932 commits in 30 days) is checked against real exports and
    pages. Its open gaps are about real input not yet seen, not about a missing oracle.
  - Another project's engine is an original design.
- **Reconsider if:** a project ports or rewrites an existing system and must match its outputs.

## 2026-11-21 — interface-review trial (jakubkrehel/skills)

- **Source:** jakubkrehel/skills, pinned at 672ae44. This follows the "Interface skills" entry below.
- **Verdict:** trial passed; installed, and added to stage 5 for link, route and flow changes.
- **Reason:**
  - On one commit it found a MEDIUM regression that the design critic missed: a detail page's only way
    back led to the full list. The critic judges screenshots, and a lost path across two pages shows in
    none of them.
  - It also found two real LOW findings, on two other commits.
- **Adopted:** `interface-review` and `better-interface` at user scope, unchanged; the installed files
  match the scanned copies. interface-review hands its findings to better-interface for severity, format
  and verdict.
- **Kept out:** the `better-*` domain skills (generic design values), `afk`, `upskill`, `state-machine`,
  `break`, `variant`.
- **Open:** the back-link regression is the project's to fix.
- **Reconsider if:** it finds nothing the critic missed in the next 10 flow-changing commits. Then
  remove it from stage 5.

## 2026-11-21 — webhook-receiver (dgalarza/agent-skills)

- **Source:** skilldemos.com. Pinned at f0968fe; `scan-package.py` found 0 hits in 104 files.
- **Verdict:** rejected as an install; its checklist is noted.
- **Reason:**
  - Its rule is "verify, persist, enqueue, acknowledge", with a 10-point test checklist and an 11-point
    review checklist.
  - One webhook receiver in the main project verifies the signature, has a unique notification id,
    tolerates duplicates, returns 503 so the provider retries, and syncs idempotently. It syncs inline
    rather than enqueueing, which was a recorded choice.
  - A second receiver there checks the secret and re-reads timestamps, so ordering is handled.
  - Both already meet the checklist points that matter. Stage 6's "assume a write runs twice at once"
    covers the rest.
- **Reconsider if:** a third provider receiver is built. Then read the skill's test checklist into its
  plan.

## 2026-11-21 — skill-diet (nicobailon/skill-diet)

- **Source:** skilldemos.com. Pinned at b93e147; `scan-package.py` found 0 hits in 17 files.
- **Verdict:** rejected.
- **Reason:**
  - Its editing rules overlap `writing-for-agents` and stage 8's "a trap a grep or test can catch gets
    that check".
  - Its before/after eval (10–15 tasks × 3 runs × 3 versions per skill) is what `skill-creator`
    benchmarks and `claude plugin eval` already do here.
  - The largest SKILL.md here is 15,616 bytes (security-audit), under the check script's 20,000-byte
    cap.
- **Reconsider if:** a skill nears the 20,000-byte cap, or a skill-creator benchmark shows a skill's
  lines doing nothing.

## 2026-11-21 — no-fake-done (fajarhide/no-fake-done)

- **Source:** skilldemos.com. Pinned at 82a0a7f; `scan-package.py` found 0 hits in 89 text files.
- **Verdict:** rejected; one idea noted.
- **Reason:**
  - no-fake-done (spec on disk, proof for each row) is covered by stages 2, 3, 5 and 7 and the done /
    unverified endings.
  - no-broken-ui and no-template-ui are covered by the design critic with screenshots and the "a control
    can render and do nothing" trap.
  - The author's own evidence is 2–4 runs per claim, and one skill still made an unrequested rewrite in
    2 of 4 runs.
  - It needs `npx skills add` and Playwright.
- **Noted, not proposed:** no-leaky-app's one-off pass over headers, cookies and caching on every kind
  of response before a public launch. It is left for one project to weigh at its launch-readiness
  milestone.
- **Reconsider if:** a shipped change is found "done" with an acceptance row that had no evidence.

## 2026-11-21 — Interface skills (jakubkrehel/skills)

- **Source:** skilldemos.com. Pinned at 672ae44; `scan-package.py` found 0 hits in 90 files.
- **Verdict:** trial proposed (interface-review only); it passed, see the trial entry above.
- **Reason:**
  - `interface-review` reviews a diff, not a screen. It expands the diff to at most five consuming
    surfaces and reads removed lines for regressions. The design critic judges screenshots and cannot
    see a removed focus style or aria-label.
  - It has `disable-model-invocation: true`, so it costs nothing until typed.
  - The rest are not proposed. The `better-*` skills give generic values that conflict with the main
    project's read-only stylesheet and its tokens. `afk` builds unattended. `upskill` overlaps the
    retrospective already here. `state-machine`, `break` and `variant` are covered by the design critic
    and screenshots.
- **Open:** the trial needs the owner's yes. Run `/interface-review` read-only on 3 recent UI commits
  that already have design-critic verdicts. Install it user-scope, without the `better-*` skills, only
  if at least 1 of the 3 finds something real that the critic missed.
- **Reconsider the rest if:** another project without a design system needs UI polish.

## 2026-11-20 — Preserve decision rationale across compaction (r/ClaudeAI 1xz8223)

- **Source:** an r/ClaudeWorkflows summary of an r/ClaudeAI comment. Five steps: a decisions file, code
  comments that point to it, `/compact` instructions to keep rationale and negative constraints, a
  handoff file for long tasks, and a human read of the handoff before `/clear`.
- **Verdict:** rejected; every step is already covered.
- **Reason:**
  - Decisions file: the main project's knowledge bundle holds 118 Decision concepts. A separate decision
    log was rejected on 4, 7 and 11 Nov.
  - Pointer comments: on 11 Nov the verdict was "wait for a measured miss". 14 code files already cite
    `docs/knowledge`, and no miss has been recorded.
  - Rationale in `/compact`: the PreCompact review on 18 Nov already covers it. A compaction on 20 Nov
    kept every standing constraint.
  - Handoff file and its read before `/clear`: role-session rotation (11 Nov) and its 18 Nov readout
    cover it. A structured handoff was rejected on 6 Nov.
  - Known, not proposed: 4 code files still say "CLAUDE.md records", although that text now lives in the
    bundle.
- **Reconsider if:** a Decision is undone right after a compaction, or deliberate behaviour with no
  pointer comment is reversed.

## 2026-11-20 — worktree-isolation hooksPath PSA (r/ClaudeCode 1xz7cbt)

- **Source:** an r/ClaudeWorkflows summary of an r/ClaudeCode PSA. Claim: an Agent call with
  `isolation: "worktree"` rewrites a relative `core.hooksPath` in the shared `.git/config` to an
  absolute path (tested on 2.1.321).
- **Verdict:** adopt in part.
- **Reason:**
  - One dashboard project is the only repo with isolated Agent runs, and its `core.hooksPath` is now
    absolute. Its transcripts only ever set it to relative `.githooks`.
  - The main Laravel project has had no isolated runs, and its `core.hooksPath` is still relative.
  - Seen on 2.1.319, older than the PSA's version. This is a correlation; it was not reproduced.
  - Effect: every linked worktree runs the main checkout's hooks, not its own branch's, so a hook change
    on a branch goes untested there. Not a data-loss risk.
- **Adopted:** a dev-workflow rule: in a repo with a relative `core.hooksPath`, do not pass
  `isolation: "worktree"` to Agent; use the project's worktree script or `git worktree add` by hand.
  After any isolated run, check `git config --get core.hooksPath` and restore it if absolute. The
  dashboard project's `core.hooksPath` repair is done: reset to `.githooks` on 20 Nov.
- **Rejected:** a PreToolUse hook that denies isolated Agent calls (3 uses in 3 months); a CI merge gate
  (no CI on these repos).
- **Reconsider if:** an isolated run is needed in the main project, or a path flips again.
- **Open:** reproduce once in a scratch clone, from a session started there.
## 2026-11-19 — claude-mem (thedotmack/claude-mem)
- **Source:** `thedotmack/claude-mem@4b48c57` (v16.0.1, Apache-2.0, about 118k stars), found through
  toprepos.vercel.app. Tarball read as data; scan-package: 16 hits, all benign; nothing installed or run.
- **Verdict:** rejected.
- **Reason:**
  - A model observer runs on every tool call, and PostHog telemetry is on by default.
  - It adds a Read deny hook, and it would capture sensitive sessions.
  - Recall is already covered by memory, the knowledge bundle and transcript search.

## 2026-11-19 — elephant-goldfish-model (google/elephant-goldfish-model)
- **Source:** `google/elephant-goldfish-model@70406c4` (v0.1.1, Apache-2.0, about 21k stars), found
  through toprepos.vercel.app. Tarball read as data; scan-package: 0 hits; nothing installed or run.
- **Verdict:** rejected as a package.
- **Kept:** its zoom_out and comprehension prompts are worth reading by hand.
- **Adopted (idea):** the drift report. Tried 19 Nov on 20 sampled knowledge-bundle notes in one project:
  7 of 20 (35%) carry stale claims, 10 of about 282 claims. The notes were fixed, and the check runs
  monthly as a scheduled task.

## 2026-11-19 — open-code-review (alibaba/open-code-review)
- **Source:** `alibaba/open-code-review@a74bcbb` (`ocr`, Go CLI, Apache-2.0, about 54k stars in six
  months, so popularity is treated as unverified), found through toprepos.vercel.app. Tarball read as
  data; scan-package: 6 hits, all benign; nothing installed or run.
- **Verdict:** rejected.
- **Reason:**
  - Its benchmark is the vendor's own: fewer tokens than Claude Code but lower recall, the wrong trade
    for `code-review`.
  - It installs itself with `npm -g` and reads the shell startup file for `ANTHROPIC_*` keys.
  - Its PHP rules are generic, and it has no Blade rule.

## 2026-11-19 — Claude-Code-Game-Studios (Donchitos/Claude-Code-Game-Studios)
- **Source:** `Donchitos/Claude-Code-Game-Studios@abc0de7` (MIT, about 40k stars), found through
  toprepos.vercel.app. Tarball read as data; scan-package: 0 hits; nothing installed or run.
- **Verdict:** rejected as a package.
- **Kept:** a size-gated Read guard and review receipts, noted but not proposed.

## 2026-11-19 — context-mode (mksglu/context-mode)
- **Source:** `mksglu/context-mode@c78022e` (Elastic License 2.0, 34k stars). Read as data; scan-package:
  4 hits, all benign; nothing installed or run.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - Its PreToolUse hook reroutes Bash, build, curl and large Read calls to an MCP tool, `ctx_execute`,
    which runs them as the user. The guard hooks here match only Bash and Bash|Read, so the hooks that
    refuse risky commands and the workflow gate would never see those commands.
  - Measured over 7 days, main threads, deduplicated: re-reading large results costs about $65 a week
    (Bash $48, text Read $6, MCP text $3, images $8). The ceiling for what it intercepts is about $55 a
    week. (Corrected: the first figure, MCP $74, counted screenshot base64 as text.)
  - Its journal logs every prompt and command, in every project.
- **Screenshots (measured 19 Nov):** images re-read in later calls cost about $8 a week (Read images
  $5.0, MCP screenshots $2.9), with image tokens taken from real dimensions. No rule needed.
- **Reconsider if:** it can run without rerouting commands, as an after-the-fact shrinker only.

## 2026-11-19 — webcraft-pro (ViviBeri/webcraft-pro)
- **Source:** `ViviBeri/webcraft-pro@fb7f324` (4 days old). Read as data; scan-package: 0 hits; nothing
  installed or run.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - A generic library of 43 skills (3,265 lines) with 4 CI workflows, and no project-specific traps.
  - It overlaps what is here: `frontend-design`, a design-critic agent, an accessibility test and a
    contrast rule, `security-review` and `code-review`, and stages 5–7.
  - Its history repeats the same commit message many times.
- **Reconsider if:** the main Laravel project needs a rendered axe-core check; then write it in that
  project's own tests.

## 2026-11-19 — worklog (Abdoul-sudo/worklog)
- **Source:** `Abdoul-sudo/worklog@2041359` (v4.5.2; a week old). Read as data; scan-package: 4
  hidden-character hits, all in a sanitizer and its tests (benign); nothing installed or run.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - A mod tracking time, tokens and API price per project: it duplicates `claude-cost`, an existing cost
    report and the review's own scripts.
  - Its price list is fetched daily, unpinned, from LiteLLM's main branch.
  - It runs in every session, including sensitive ones, reading every user message for ticket ids. Its
    data stays local. (Updates are not unreviewed: v4.5.2 is a tagged release and auto-update is off by
    default, so a new version comes only on `claude plugin update`.)
- **Method note:** dedupe transcript spend by `message.id`: one line is written per content block, and
  7.4% of distinct spend repeats across fork and resume files. The 25 Nov re-measure must do this;
  `claude-cost` is not affected. No rule change.

## 2026-11-19 — "Lead–worker Claude Code development with independent verification" (r/ClaudeWorkflows)
- **Source:** an r/ClaudeWorkflows summary of r/ClaudeCode post `1xzhmhe`. No repository; only the
  summary was read.
- **Verdict:** already in place. Nothing to add.
- **Reason:** each step has a counterpart here:
  - Lead and worker: stage 4 subagents with implementer briefs (tmux dispatch was rejected on 2 Nov).
  - The lead reruns the suites: stage 5.
  - Real use and first run: stage 5 `run` and screenshots, the stage 7 live check, and the empty-state
    trap.
  - Attack and security reviews: stage 6 `code-review` and `security-review`.
  - Settings isolation: `--setting-sources project`, kept on 11 Nov.
  - Version bumps: the release procedures.
- **Reconsider if:** a shipped defect needed a defender/attacker review, or a first-run defect escapes
  the empty-state trap.

## 2026-11-18 — claude-code-usage-analysis (inevolin/claude-code-usage-analysis)
- **Source:** `inevolin/claude-code-usage-analysis@e9451a4` (MIT, 96 stars; repo created 13 Nov 2026).
  Tarball read as data; scan-package: 0 hits in 95 files; nothing run.
- **Verdict:** nothing to install.
- **Reason:**
  - Its compact-before-a-break and short-tool-output rules are already here, from the two cost rules
    adopted 18 Nov (dev-workflow.md "Session size").
  - The analyzer and its `/claude-code-usage-check` skill duplicate the review's own scripts.
  - Finding: idle compact never fired here. All 45,942 calls came from claude-desktop (Claude Code
    2.1.325); of 177 automatic compacts, none came after an idle gap; rebuilds at 200k or more cost $65 a
    week. Tested 18 Nov: it does not fire in Desktop. A session at 233k with its process alive had no
    compact boundary after 68 minutes idle. The 200k+ idle rebuilds ($65 a week) rely on the Compact now
    rule.
  - Desktop's 1.80x overhead against the CLI is untested on this setup, so no switch is proposed.
- **Reconsider if:** a Claude Code release makes idle compact fire in Desktop, or a measured
  Desktop-vs-CLI gap appears.

## 2026-11-18 — "Context preservation with pre/post-compact hooks and TRAPS.md" (r/ClaudeWorkflows)
- **Source:** a pasted r/ClaudeWorkflows summary of an r/ClaudeCode comment on post `1xr0nz5`. No
  repository; only the summary was read.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - Its 440k compaction threshold would raise cost here: sessions compact at 300k
    (`CLAUDE_CODE_AUTO_COMPACT_WINDOW` and the Stop nudge), and cache reads are 44% of spend.
  - Measured: 520 compactions in 91 sessions (272 auto, 248 manual), median 267k tokens before
    compacting.
  - A shell hook can't pick what is "critical". The knowledge bundle's Trap concepts and the role
    memories' Open items already hold the traps, and Claude Code reloads CLAUDE.md and the memory index
    after a compaction.
- **Reconsider if:** a session repeats a recorded trap right after a compaction.

## 2026-11-18 — "AI code review: independent review with separate implementation, or a one-shot patch in a worktree" (r/ClaudeWorkflows)
- **Source:** a pasted r/ClaudeWorkflows summary of an r/ClaudeCode comment on post `1xrrxv8`. No
  repository; only the summary was read.
- **Verdict:** already in place. Nothing to add.
- **Reason:**
  - Reviewers are read-only and separate from the code they judge: 283 verdicts logged.
  - `code-review` findings already carry a `failure_scenario`.
  - The fixer writes the failing test (TDD, and the implementer agent's red run).
  - All changes go through worktrees.
- **Reconsider if:** a defect is traced to `code-review --fix` applying findings in the same session, the
  one difference from the post.

## 2026-11-18 — sharur (ilien-dev/sharur)
- **Source:** `ilien-dev/sharur@88c6454` (MIT, 7 stars, 32 commits; repo created 16 Nov 2026). Read 3 of
  88 files as data (the style, README, BENCHMARKS by grep); scan-package: 0 hits in 88 text files;
  nothing installed or run.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - A one-paragraph terse output style: 25 words or fewer, "Fewest tool calls", tool descriptions of 3
    words or fewer. It claims -21% cost against Concise on medium tasks (Opus 5.5, two small Python
    fixtures).
  - Measured over 7 days: spend $2,405, output 19% ($457). Of assistant output, reply text is 15%, tool
    input 79% and thinking 6%. Ceiling about $69 a week (2.9%); likely saving about $35 a week (1.4%).
  - It conflicts with the report-what-you-ran rule and the done/unverified ending, the Bash description
    rule, the app's check-ins and the verification habits.
- **Kept:** "Say what was wrong, not a label for it." Needs no change.

## 2026-11-17 — cache-maxxing (5m0k3/cache-maxxing)
- **Source:** `5m0k3/cache-maxxing@a363b69` (v0.4.0; MIT, 7 stars, 4 commits, repo created 17 Nov 2026).
  Read 6 of 29 files as data; scan-package: 0 hits in 21 text files; nothing installed or run.
- **Verdict:** deferred until the 18 Nov rotation readout. Nothing proposed.
- **Reason:**
  - A user-scope plugin: a UI mod shows a prompt-cache countdown bar on a 1-second timer in every
    session; `/cmaxx-handoff` writes a Haiku brief into `.claude/handoffs`; `/cmaxx-update` runs `claude
    plugin update` from a repo that is hours old.
  - Measured over 7 days: 296 cold rebuilds (1 h or more idle, 50k tokens or more), 38.7M tokens, 19% of
    cache writes. The owner started 207 of them (27.5M tokens), at most about 5% of input-side cost.
  - The handoff overlaps the session-rotation trial, which reads out on 18 Nov.
- **Kept:** a cold-rebuild count, for the cost report or `claude-cost`.
- **Reconsider if:** the 18 Nov rotation readout leaves cold rebuilds a large share of spend.

## 2026-11-17 — unparalleled-skillset (Phantom-Con-Artist/unparalleled-skillset)
- **Source:** `Phantom-Con-Artist/unparalleled-skillset@ac7a387` (MIT, 55 stars; repo created 25 Oct
  2026, its author's account 30 Aug 2026). Read the frontmatter and outlines of the 3 SKILL.md files,
  `package.json`, a grep of `lib/` and `bin/`, `lib/hook.js` and the audit loader; scan-package: 0 hits
  in 697 text files; nothing run.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - 3 model-invoked design skills; unparalleled-ui triggers on dashboards, forms and settings, and in the
    main Laravel project 383 of 815 commits in 30 days touched views, CSS or JS.
  - It redesigns, against that project's read-only stylesheet, generated dark stylesheet and existing
    theme.
  - Same class as taste-skill, hallmark, impeccable and form-and-force, all rejected; their checks are
    already in the design-critic agent.
  - It needs npm, Playwright and Python, and ships a prebuilt 566 KB `.wasm` plus model files.
  - `hook --write` adds a UserPromptSubmit prompt-rewriting hook to the project's `settings.json`.
- **Reconsider if:** a new project with no design system and a JS toolchain wants a bespoke public site;
  then copy only unparalleled-website, manual-only, with no hook and no prebuilt WASM.

## 2026-11-17 — marketingskills (coreyhaines31/marketingskills)
- **Source:** `coreyhaines31/marketingskills@1f83744` (MIT, 61k stars), picked from a weekly trending
  list. Read the frontmatter of all 53 skills, `partners.json` and the tools layout; scan-package: 0 hits
  (825 files); nothing run.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - 53 model-invoked skills whose descriptions total 18,768 characters, about 4.7k tokens every session.
  - copywriting and copy-editing overlap the plain-language skill and the public-wording rule; the SEO
    skills overlap an existing SEO monitor.
  - `partners.json` is a partner registry, and 113 skill files contain partner, affiliate or utm text.
  - 68 vendor CLIs; no ads or email marketing work exists here.
- **Reconsider if:** paid acquisition or an App Store listing push starts; then copy one skill (aso or
  launch) as manual-only, after reading it.

## 2026-11-17 — humanizer (blader/humanizer)
- **Source:** `blader/humanizer@b48c832` (MIT, 70k stars), picked from a weekly trending list. Read 3 of
  11 files; scan-package: 0 hits; nothing run.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - It is the parent of ste80-humanizer (same 26 patterns, v4.0.0), rejected on 10 Nov.
  - It does the same job as the plain-language skill already here (32 KB against 3.3 KB), with an
    overlapping "editing or reviewing prose" trigger.
  - Pattern 19 (bold labels) conflicts with the house layout.
  - Its one missing rule (semicolons) was already taken on 10 Nov.

## 2026-11-17 — unslop-ui (felipebasurto/unslop-ui)
- **Source:** `felipebasurto/unslop-ui@52179cc` (MIT, 25 stars), via an r/ClaudeWorkflows post of
  r/ClaudeCode `1xxl5uo`. Read 5 of 31 files; scan-package: 0 hits; nothing run.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - Its regex counter reads html, js, ts, tsx, vue, svelte and astro, not `.php`; the main Laravel
    project has 350 `.blade.php` views (the same blind spot as form-and-force, 8 Nov).
  - The tells it targets barely occur in those Blade views: "Oops" 0, "Click the/here" 0, "This chart
    shows" 0, `animate-pulse` 0, `uppercase` 4.
  - Where it would fire, it fights recorded design: 200 "·" meta strings, about 700 visible em dashes,
    117 eyebrow/kicker hits.
  - Copy already goes through the plain-language skill, the design-critic agent and the public-wording
    rule.
  - Its writing rules depend on Cursor's pstack plugin.
- **Kept:** an unverifiable claim becomes a task, never a rewrite; a clean screen gets no edits. No
  change made.
- **Reconsider if:** a project with a React, Vue or HTML front end and generated marketing copy joins the
  workflow; then run it once by hand on one page, after reading `count_tells.py` in full.

## 2026-11-17 — Management folder, lead session and "check every CI run" (Reddit post)
- **Source:** a pasted r/ClaudeWorkflows summary of r/ClaudeAI post `1xy20uv`; no code is published, read
  0 files, nothing to scan.
- **Verdict:** mostly rejected. The one proposal was adopted into a scheduled morning scan; the option
  for the main Laravel project was adopted too.
- **Reason:**
  - STATUS, OPEN, decisions and inbox files: the knowledge bundle, the morning scan and 96 Decision
    concepts already do this; a decision log was rejected on 4, 7 and 10 Nov.
  - The lead session and worktree layout: covered by the dev-workflow stages and the implementer agent.
  - The game-specific checks have no matching work here.
  - A per-session "check every CI run" rule: in 30 days only 8 of the 176 sessions that pushed to main
    ran `gh run`, and the failure that matters now is shared, not per push.
- **Adopted:** one line in the morning scan with main's latest CI conclusion and the time of the last
  green run.
- **Adopted (change in that project):** run `tests.yml` daily plus on demand (`schedule` +
  `workflow_dispatch`) instead of on every push.
- **Reconsider if:** a red run with real failing tests stays on main for more than one scan cycle (then
  the per-session CI rule).

## 2026-11-17 — Cross-model review queue through a credential-isolated GitHub worker (Reddit comment)
- **Source:** a pasted r/ClaudeWorkflows summary of a comment on r/ClaudeCode post `1xxvbo6`; the
  implementation is private, read 0 files, nothing to scan.
- **Verdict:** rejected. Nothing installed, nothing proposed.
- **Reason:**
  - No second model family is installed (`gemini`, `codex`, `agy`, `grok`, `ollama` all absent, checked
    17 Nov); the worker would have nothing to run.
  - It sends source code to a second vendor, which some projects here forbid.
  - It adds a GitHub App, a worker that holds credentials and a queue to guard, with no measured defect
    that in-family review missed.
- **Kept:** keep the other engine's credentials out of the session, and check the responder identity and
  request id.
- **Reconsider if:** a second family is installed for other reasons AND the code-review corrections
  tables show defects that both the plan review and code-review passed (one project only).

## 2026-11-16 — "Claude Code SEO skills compared" (AI Parabellum)
- **Source:** aiparabellum.com/claude-code-seo-skills-compared, read through a WebFetch summary; no repo
  cloned, so no scan. Twelve packs, most "read only, not loaded".
- **Verdict:** not adopted. Nothing proposed.
- **Reason:**
  - An existing SEO monitor already covers SEO from first-party data (Search Console, URL Inspection API,
    crawls).
  - The search packs need a Ryze or NotFair sign-in, which sends search data to a third party.
  - The rest are ads, social, e-commerce or copy packs with no matching work here; claude-skills-founder
    adds about 1,100 tokens to every session.
  - The only measurement is one 17/100 score on a stub page; licences and "read-only" claims were
    untested.
- **Reconsider if:** paid campaigns start or AI-visibility checks are wanted; then trial
  `open-seo-mcp-skills` (8 skills) in a throwaway directory, scanned first.

## 2026-11-16 — "Building always-on agents" (Anthropic article, 13 Nov 2026)
- **Source:** Anthropic's article, read through a WebFetch summary; no code.
- **Verdict:** nothing to adopt. Nothing proposed.
- **Reason:**
  - The scheduled roles already follow its pattern: timers, durable memory, credentials kept out, a
    classifier on risky actions, deferred approval in chat, and report-only output.
  - Its event inbox and outbox do not apply here.
  - Gap noted, unmeasured: only 4 of 21 scheduled-task definitions say how they avoid repeating a
    finding. The report-only scans keep no record of what they reported.
- **Reconsider if:** the main Laravel project gains an event-driven agent that acts for users.

## 2026-11-16 — my-ai-coding-workflow (vaibhav-space/my-ai-coding-workflow)
- **Source:** github.com/vaibhav-space/my-ai-coding-workflow@e9f5403 (no license). Read 5 of 5 files,
  Markdown only; `scan-package.py`: 0 hits. Nothing installed.
- **Verdict:** rejected. Nothing proposed.
- **Reason:**
  - It is Superpowers plus Ponytail (reviewed 10 Nov) plus three prompts; stages 2–7 already cover them.
  - The one step lacking here in that form is an adversarial plan review, but nothing measured shows a
    gap: the plan review returned "fix first" 36 times and "ready" 28 times in 30 days, and none of the 9
    labelled bug causes in the main Laravel project is a race or retry failure.
  - Its per-response [Active] badge and "never push" rule conflict with the rules here.
- **Kept:** "read every untracked file; `git diff` does not show them", held until a review is found to
  have missed one.

## 2026-11-16 — claude-cockpit (MPMyburgh/claude-cockpit)
- **Source:** github.com/MPMyburgh/claude-cockpit@4464778, an agent-activity sidebar mod. Read 7 of 12
  files; `scan-package.py`: 0 hits. The code uses only the mod engine (no fs, network or child process).
  Nothing installed or run.
- **Verdict:** not adopted now. Nothing proposed.
- **Reason:**
  - The need is real: 632 background Agent calls in 14 days, across 53 sessions.
  - All 374 sessions ran in the desktop app, where the mod pane is untested.
  - It needs `CLAUDE_CODE_PLUGIN_DIRS` in settings.json and CLI 2.1.322 (installed: 2.1.319).
  - Its Haiku and Sonnet cache-read prices disagree with `claude-cost`'s.
- **Kept:** the "quiet 3 minutes" and "waiting on approval" signals.
- **Reconsider if:** the CLI reaches 2.1.322 and a one-session `--plugin-dir` trial is wanted.

## 2026-11-16 — llm-app-security, J.A.S.O.N. (jasonmello/llm-app-security)
- **Source:** github.com/jasonmello/llm-app-security@33b22a3. Read 5 of 53 files; `scan-package.py`: 0
  hits. `ship-gate.cjs` makes no network calls or writes, but it reads `.env`. Nothing installed or run.
- **Verdict:** rejected. Not installed; nothing proposed.
- **Reason:**
  - The same kind of skill as software-audit-skill (rejected 2 Nov): stage 6 `security-review` and the
    quarterly security audit already cover it.
  - Its LLM-feature checks already pass on the main Laravel project: 8 `IsReadOnly` MCP tools, no writes
    in the MCP code, the MCP route throttled.
  - Its `.env` reading conflicts with a rule here.
- **Kept:** the 02 §6 tool-authorization checklist, as a note for the day an MCP tool in that project
  writes.

## 2026-11-16 — pelloux-guidelines, re-review (RemiPelloux/pelloux-guidelines)
- **Source:** github.com/RemiPelloux/pelloux-guidelines@3b5327d. Read 9 of 76 files; `scan-package.py`: 0
  hits. Its own audit was not run on the main Laravel project; the limits were measured with the
  reviewer's own script. Confirms the 15 Nov entry below, now pinned.
- **Verdict:** rejected. Not installed; nothing proposed.
- **Reason:**
  - Its rules duplicate CLAUDE.md's Scope section and the dev-workflow stages.
  - Conventional Commits and its "no push to production branch" rule conflict with the rules here.
  - The main Laravel project would start with about 510 baseline entries: 46 PHP files over 440 lines, 29
    controllers over 220, and about 430 functions over 27 lines.
  - Nothing measured shows size causing review pain: 4 of 713 commits in 30 days mention splitting.
- **Kept:** the ratchet idea, which already runs as tests (that project's CLAUDE.md under 400 lines,
  dev-workflow.md under 1,300 words).

## 2026-11-16 — Kanban Pro (Electron Kanban board of Markdown tickets)
- **Source:** unpinned; source not found. Reddit was blocked to the reviewer and 6 GitHub searches found
  no repo; it looks like a binaries-only release. Read 0 files; nothing installed or run.
- **Verdict:** rejected. Not installed; nothing proposed.
- **Reason:**
  - It would be a third task store. The main Laravel project already has 150 plans read from git, 87 open
    issues, and 67 of 713 commits in 30 days that close an issue.
  - Its binaries cannot be reviewed.
  - It writes its own CLAUDE.md and AGENTS.md beside the existing ones.

## 2026-11-16 — Claude Code cost-saving tips (Reddit summary)
- **Source:** a Reddit summary (idle sessions, subagent pins, CLAUDE.md and MCP pruning, `/context`); no
  code to pin.
- **Verdict:** partly useful. Both proposals adopted into dev-workflow.md.
- **Reason:**
  - Requests resumed after more than 1 h idle are 0.8% of requests but 22.8% of cache writes (256k each,
    against 65k for a fresh start): about 8–9% of spend, mostly long sessions in one project.
  - general-purpose is pinned to Sonnet, but 111 of 391 calls since 7 Nov passed `model: opus` ($119 on
    Opus against $49 on Sonnet over 9 days).
  - Always-loaded files (CLAUDE.md, MEMORY.md, dev-workflow.md) are about 6k of an 86k session start, so
    pruning them saves little.
  - MCP pruning is out: connectors stay on by choice.
  - The claim that frontmatter pins stop a CLAUDE.md reload is unsupported.
- **Adopted:** (1) a habit: after more than 1 h idle, start new work in a fresh session or after
  `/clear`; (2) a dev-workflow.md rule: `model: opus` on general-purpose only for judgment work.
## 2026-11-16 — Audit local settings for committed secrets (Reddit summary)
- **Source:** a Reddit summary; no code to pin. The audit was run once.
- **Verdict:** audit run; nothing committed has leaked. Keeping the script for recurring scans is
  proposed.
- **Reason:** in 15 repos, `settings.local.json` is ignored everywhere and tracked nowhere. One project
  committed it once (added, then deleted) and that copy is clean. The 3 public repos have never held it.

## 2026-11-16 — local-model-mcp (ejstembler/local-model-mcp)
- **Source:** gitlab.com/ejstembler/local-model-mcp@d6a69bf6. Read 5 of 5 files; `server.mjs` read by
  outline plus its file-access and search code, not every line. The package scan: 0 hits. Nothing
  installed or run.
- **Verdict:** rejected. Not installed; nothing proposed.
- **Reason:**
  - It delegates read-only research to a local Ollama model. This Mac is an 8 GB M2 with no Ollama, and
    its memory guard reads `/proc/meminfo`, so the guard is skipped on macOS.
  - With no ripgrep here, its search falls back to `grep -rnE`, which also searches hidden files such as
    `.env`.
  - Attachments are confined only to `$HOME`, so a local model's answer could carry secrets back into
    Claude's context.
  - The Reads it would take over are about 13% of tool-result volume, and that work is already cheap
    through Sonnet Explore.
- **Reconsider if:** a 32 GB+ machine has Ollama, and a version confines reads to one project and refuses
  dotfiles.

## 2026-11-15 — ProjectArchitect (Druthulu/ProjectArchitect)
- **Source:** github.com/Druthulu/ProjectArchitect@f01142f. Read 10 of 689 files with `gh api`; the
  package scan found 0 hits in 683 text files; nothing installed or run.
- **Verdict:** rejected. Not installed; nothing proposed.
- **Reason:**
  - It replaces the workflow wholesale: 11 user-level hooks on every event, its own statusline, and
    todo, autocompact and away-summary forced off. It empties commit attribution, which breaks the
    trailers, and denies `git push`, which breaks push-to-main. It brings a second plan and rule system.
  - Its optional external coders on OpenRouter would breach confidentiality.
  - Its savings claim is not a matched comparison. Measured here (30 days, main sessions): context per
    request median 225k, mean 319k; at session start median 86k. Whole-file Reads over 20k chars, the
    case its read guard blocks, are 102 of 4,627 Reads (2.2%), so the guard is not worth a hook.

## 2026-11-15 — slidebaby (danielmansz/slidebaby)
- **Source:** github.com/danielmansz/slidebaby@e17a82d (v1.2.0; a custom source-available "Slidebaby
  Community License 1.0", not OSI; 3 stars; created 9 Nov 2026). Read 7 of 212 files with `gh api`; none
  of its 54 scripts read; nothing installed or run.
- **Verdict:** rejected. Not installed.
- **Reason:**
  - It makes HTML and PDF in one fixed template, with no PPTX output and no custom colors or fonts ("a
    profile does not implement themes, custom fonts or colors").
  - Decks asked for here are PPTX in brand colors: of 35 deck messages from the owner in 90 days, 25
    are in one project, 10 name PPTX or PowerPoint, and none asks for an HTML deck.
  - Already covered by python-pptx with a deck check script, anthropic-skills:pptx, graphally, dataviz
    and the PowerPoint MCP.
- **Kept:** nothing new. The deck check script already estimates text fit and checks that nothing runs
  off the slide.
- **Reconsider if:** a shareable HTML deck in a neutral look is wanted, with no PPTX or brand needed,
  and the Slides artifact type does not serve it.

## 2026-11-15 — safe-install (vslipchenko/ai, skills/safe-install)
- **Source:** github.com/vslipchenko/ai@2de5c96 (MIT, 0 stars). Read 14 of 84 files with `gh api`;
  nothing installed or run.
- **Verdict:** not installed. Two review-method changes adopted.
- **Reason:**
  - Installs are rare and always need the owner's approval.
  - Every scan is a paid `claude -p` call.
  - Its plugin path runs `claude plugin install`, which is a settings change.
- **Adopted:**
  1. Each Source line names owner/repo@sha and "read N of M files". Today 3 of 99 entries pin an
     upstream SHA.
  2. Run the fixed-check script over a downloaded package before reading it. Its 17 rules found 0 hits
     in 1,344 installed text files; 3 of 3 planted test files were caught.
- **Kept:** pasting a tool's JSON output into an eval prompt, to grade a skill's decision logic without
  a shell.
- **Re-review when:** installs become frequent or unattended, or a reviewed package carries hidden text.

## 2026-11-15 — Sourced family tree with regression tests (r/ClaudeWorkflows card)
- **Source:** the r/ClaudeWorkflows card "Research and publish a sourced family tree with agent-assisted
  regression tests". Checked against one project only; nothing changed.
- **Verdict:** not adopted as a workflow.
- **Reason:**
  - The project already has sources for each person with an archive-host allowlist, an unverified flag,
    a blocking privacy check and 83 tests. Its privacy rule is stricter than the card's.
  - One gap: there is no date-consistency check.
- **Kept:** a possible project change for the owner, not a workflow change: an advisory date-consistency
  report.

## 2026-11-15 — Test-integrity Stop hook (r/ClaudeWorkflows card)
- **Source:** the r/ClaudeWorkflows card "Enforcing Test Suite Integrity and Agent Honesty with Claude
  Code Hooks and Permissions": a Stop hook that runs the suite, and deny rules on editing tests. Nothing
  changed.
- **Verdict:** rejected. Nothing changed.
- **Reason:**
  - A Stop hook that runs the suite: the PHP suite takes about 11 minutes, the main Laravel project has
    about 350 turn ends a day (2,473 owner prompts in 7 days), and parallel runs share a database and
    race. It would cause the failures it targets. Commit time is the right point, and that rule already
    exists: all three suites by exit status, and verification-before-completion.
  - Deny Edit on tests: the project has no `tests/regression/`. Since 15 Oct, 320 of 652 commits change
    existing tests. Of the 36 latest that remove an assertion, 5 remove more than they add, all design
    commits removing the markup that was checked. No case of a test weakened to pass was found (a
    sample, not every commit).
  - The card puts deny rules in CLAUDE.md. CLAUDE.md does not set permissions; settings files do.
- **Kept:** if a weakened assertion is ever caught, a commit-time check: a test diff that removes more
  assertions than it adds, with no reason in the commit message.

## 2026-11-15 — pelloux-guidelines (RemiPelloux/pelloux-guidelines)
- **Source:** github.com/RemiPelloux/pelloux-guidelines (MIT, 1 star, one day old): ten coding rules,
  hard size limits (PHP: file 400 lines, controller 200, method 25, 4 parameters), a Python audit with a
  baseline ratchet, a PostToolUse hook on Write/Edit, pre-commit and CI. Nothing installed, and Pelloux's
  own tool was not run.
- **Verdict:** rejected. Nothing installed.
- **Reason:**
  - Measured on the main Laravel project's `app/` (an approximate counter): 46 of 985 files over 440
    lines, 29 of 148 controllers over 220, 444 of 4,077 methods over 27 lines, 61 methods with 5 or
    more parameters. That is about 580 baseline entries, each a split-or-ask on the next edit.
  - Its prose rules are already covered: the project's Scope rule, superpowers TDD and debugging,
    `git commit <path>`, worktrees.
  - The limits answer no recorded defect: none of the 37 recorded traps is about length.
  - It needs a hook and a settings change.
  - Its PHP profile conflicts with the project: pint --dirty, strict_types, and Conventional Commits
    against its "Area: change" subjects.
- **Kept:** the baseline ratchet shape, if a size rule is ever adopted; rule 3's "name three fixes,
  default to the failure point".

## 2026-11-15 — said-vs-meant (gameclimb/said-vs-meant, "Turn Unstated Requirements into Runnable Checks")
- **Source:** github.com/gameclimb/said-vs-meant, from an r/ClaudeWorkflows card. No license file.
  Nothing installed.
- **Verdict:** not adopted. Nothing installed.
- **Reason:**
  - It was tested only on one-shot greenfield Python builds with no one to ask. Here, stage 2
    brainstorming with owner spec approval, the stage 6 security review and run-twice rule, and the
    main project's always-loaded rules cover the same ground.
  - Its "make the decision yourself" line conflicts with the approval rules. Its --tax example (13
    lines grown to 45) conflicts with "least complex change".
  - Its headline protection, login-guess limiting, is already in the main project.
- **Kept:** the question "What did you decide not to do, and why?". Plain Opus knew its omissions and
  said so only when asked. A `left out` line in the implementer report is the change to try if an
  omission that was known but not said ever causes a bug.

## 2026-11-14 — alyn.dev "Top 10 AI Skills This Week" (9 Nov 2026 list)
- **Source:** alyn.dev's weekly list of ten skills, 9 Nov 2026. Nothing installed.
- **Verdict:** rejected. Nothing adopted, nothing installed.
- **Reason:**
  - Already reviewed, verdicts stand: mattpocock/skills, pbakaus/impeccable, Leonxlnx/taste-skill,
    cloudflare/security-audit-skill (adopted), DietrichGebert/ponytail.
  - morluto/rea: out of scope.
  - janestreet/agent_skills socratic-tutor: 0 of 8,288 owner messages ask to be taught; not a workflow
    tool.
  - addyosmani/agent-skills: a second process set that overlaps superpowers, which fired 366 times in
    30 days.
  - affaan-m/everything-claude-code: 314 skills plus global hooks and its own memory; no gap it fills.
  - "Academy Guide" is anthropics/skills, already installed as anthropic-skills.
- **Kept:** Addy's evals/README measurements. A description clause saying the skill applies "even when
  the code/diff is pasted inline and the answer looks obvious" took review 7/27 to 21/27, TDD 6/24 to
  19/24 and debugging 0/9 to 15/15 fires, with must-not-fire prompts at 0. Numbers must carry the model
  and CLI version. First thing to try if a skill here under-fires.

## 2026-11-14 — supervisor-orchestrator (Ranteck/supervisor-orchestrator, "supervisar")
- **Source:** github.com/Ranteck/supervisor-orchestrator (MIT, 8 stars, created and last pushed 13 Nov
  2026): a supervisor session over parallel orchestrators, a Spanish skill on the Orca terminal app.
  Read with `gh api`; nothing installed or run.
- **Verdict:** rejected. Not installed.
- **Reason:**
  - It needs Orca and the author's handoff-clear skill.
  - Everything it adds already exists natively: one project supervises feature sessions through
    `start_session` and side-session events, SendMessage wakes peers, a session review collects what
    waits on the owner, and the rotation trial covers handoff.
- **Kept:** its four-message rule (sign-on, question, decision, close), if that project's context growth
  becomes a cost.

## 2026-11-14 — claude-beacon (kevinrossen/claude-beacon, r/ClaudeWorkflows card)
- **Source:** github.com/kevinrossen/claude-beacon (MIT, 0 stars, created and last pushed 13 Nov 2026): a
  hook, a server and a menu-bar app that show Claude Code session states across machines. Read with
  `gh api`; nothing installed or run.
- **Verdict:** rejected. Not installed.
- **Reason:**
  - One Mac. The desktop app's sidebar, notifications, a session review scan and Remote Control already
    show what is working or waiting.
  - It would add a global hook that posts session titles and project folders over plain HTTP.

## 2026-11-14 — tq-forge (tanishq286/tq-forge)
- **Source:** github.com/tanishq286/tq-forge (MIT, 4 stars, created 5 Jun 2026, pushed 14 Nov 2026; npm
  `tq-forge`): a skill and agent factory, a context optimizer, hook mods and model sync. Read with
  `gh api`; nothing installed or run.
- **Verdict:** rejected. Not installed.
- **Reason:**
  - The always-loaded text it shrinks is about 3,600 tokens here (no user CLAUDE.md, rules already
    path-scoped, MCP deferred), at most $11 a week.
  - Its optimizer and its background auto-improve hook would rewrite CLAUDE.md, skills and agents that
    are versioned here.
  - Its mods and sync-models are settings and hook changes.

## 2026-11-14 — Peer (andykear/Peer, anti-sycophancy sounding board)
- **Source:** github.com/andykear/Peer (skill CC BY 4.0, tests MIT; 11 stars; created 7 Nov 2026, pushed
  13 Nov). Read with `gh api`; nothing installed or run. Not `oesoll/peer` (messaging, rejected 7 Nov).
- **Verdict:** not adopted. Nothing installed.
- **Reason:**
  - It is the best-tested skill of its class reviewed here: 144 blind pairs, raw data committed.
  - 30 days here show 0 flattery openings in 4,761 replies and 0 reversals without new information.
  - Its fresh-agent read is already practice (a design critic and a plan check).
- **Kept:** its one-sentence rule, if caving ever appears. It is CC BY 4.0: attribute Andrew Kear.

## 2026-11-14 — project-atlas (abhiyarecord-hue/project-atlas)
- **Source:** github.com/abhiyarecord-hue/project-atlas (MIT, 0 stars, created 9 Nov 2026, pushed
  10 Nov): a repo index plus a SessionStart hook, so code is fetched in fewer calls. Read with `gh api`;
  nothing was run.
- **Verdict:** rejected for now. Not installed.
- **Reason:**
  - Exploration-only requests cost $53 a week in main sessions and $66 in subagents. Its hook cannot
    reach the subagents.
  - The realistic saving is $11–30 a week (1–3%), from a Python benchmark with 2 runs per arm.
  - It is a global hook and writes `.atlas/` into every repo.
  - Batching reads is already a CLAUDE.md rule.

## 2026-11-14 — "Dispatch headless coding agents across machines using GitHub issues" (r/ClaudeWorkflows card)
- **Source:** an aggregator card (a comment on r/ClaudeCode). No runner source was published.
- **Verdict:** rejected. Nothing to install.
- **Reason:**
  - It fixes idle-agent polling, which never happens here (0 ScheduleWakeup or `/loop` calls in 30
    days).
  - Scheduled tasks already start fresh runs.
  - One Mac only.
  - It would feed issue text into unattended code-writing runs.
  - No runner source was published.

## 2026-11-13 — Chisle (JayPokale/Chisle)
- **Source:** github.com/JayPokale/Chisle (MIT, 777 stars, created 30 Jun 2026, pushed 7 Nov 2026): an
  output ruleset, a PostToolUse hook that compresses tool output, and a nudge to reuse the cache.
  README, file tree and the compression hook's comments were read with `gh api`. Nothing was installed
  or run.
- **Verdict:** rejected for now. Nothing installed.
- **Reason** (measured over 7 days, $1,013 total):
  - Its tool-output trim would save about $16 a week (1.6%).
  - Context rewrites after gaps of an hour or more cost $75 (7.4%), and a nudge recovers only part of
    that.
  - Output is 16% of spend, and the Concise style and the Scope rules already cut it (the same reasoning
    as the Ponytail verdict of 10 Nov).
  - Installing it adds hooks on every tool call, which is a settings change.
- **Re-checked (25 Nov):** still not adopted, at 3.14.2 (4491077; the package scan 0 hits; nothing run).
  - Spend was $1,134 over 7 days, 16% of it output. A 48% trim of large tool output saves about $19
    (1.7%).
  - New filters' reach: calls that are one recognized command are 2.5% of Bash characters; mixed calls
    are 32.5% at most (its `classify()` was approximated, its code not run).
  - New objection: multi-commit default `git log` bodies are cut to three lines, which would hide the
    `Workflow:` line on 108 of one project's 120 commits since 18 Nov (counted on bodies). `--format`
    and `| cat` are exempt.
  - Its Opus 5.5 agent task cost 81% of the bare model's, over 3 runs; its own docs call small gaps
    noise.
  - Its prose section gives way to an active output style, so with Concise on only its code rules would
    load. That lowers the output saving here further.
- **Feedback:** posted as JayPokale/Chisle issues 57 and 58, with a comment on issue 57 about
  `git status && git diff`: https://github.com/JayPokale/Chisle/issues/57#issuecomment-7162577936
- **Re-review when:** Bash re-read passes 10% of weekly spend, or they publish a run on top of an output
  style and an existing CLAUDE.md.

## 2026-11-13 — Blueprint (jbw9/blueprint)
- **Source:** github.com/jbw9/blueprint (3 stars, no license, created 13 Sep 2026, pushed 13 Nov 2026), a
  desktop app that draws a visual map of a codebase. README, file tree, the credit relay route, the
  generator's Claude Code runner and the telemetry module were read with `gh api`. Nothing was
  downloaded or run.
- **Verdict:** not adopted. Not installed.
- **Reason:**
  - Its installer is `curl | sh`, and it installs Node, the Xcode tools, Linux libraries (with sudo) and
    Claude Code.
  - Telemetry is on by default.
  - Its "Blueprint credit" mode relays code to the author's proxy, which is ruled out for sensitive
    work.
  - Its generator runs `claude -p` with `--setting-sources ""`, so the guard hooks here do not apply.
    Built-in tools are off, so the risk is low.
  - It has no license.
  - For the main Laravel project, the knowledge bundle and the monthly architecture scan already cover
    the need.

## 2026-11-13 — vibe-bill (globalmpc/vibe-bill)
- **Source:** github.com/globalmpc/vibe-bill (MIT, 3 stars, created and last pushed 12 Nov 2026), a
  running-cost estimator skill. README, SKILL.md and the file tree read with `gh api`; the bundled
  script was grepped as data, never run.
- **Verdict:** rejected. Not installed.
- **Reason:**
  - It detects only package.json, requirements.txt and the JS, Python and Deno env patterns, so it
    cannot see the main Laravel project's LLM code (63 PHP files in `app/`).
  - Its service list is Vercel, Supabase and Clerk, and does not cover the hosting used here.
  - The repo is one day old.
  - Its safety reads clean: it refuses .env files in code, its only network access is pricing pages, and
    it has no child_process.

## 2026-11-13 — "Enforce a design system with lint hooks and viewport checks" (r/ClaudeWorkflows card)
- **Source:** an aggregator card. The underlying post was not read.
- **Verdict:** rejected. Nothing to install.
- **Reason:**
  - The drift it guards against measured zero on 13 Nov: 0 arbitrary-value Tailwind classes in one
    project, and 0 undefined `var(--…)` in another's CSS (70 defined, 3,371 uses).
  - The viewport check already exists as dev-workflow stage 5 plus a design critic.
  - A lint-and-tsc PostToolUse hook would run on every edit in every project, and those checks already
    run before commit.
- **Re-review when:** a front end starts showing arbitrary values or undefined custom properties.

## 2026-11-13 — "Robust Development Workflow ... Lessons from Building Aptly" (r/ClaudeWorkflows card)
- **Source:** an aggregator card on an r/ClaudeCode post by Aptly's maintainer (Aptly rejected 12 Nov).
  The post itself was not read.
- **Verdict:** rejected. Nothing to install.
- **Reason:** it contributes one rule: a measurement of what ran filters by each event's own timestamp,
  never by file mtime, and checks the child's `message.model`. That lesson caught the wrong Sonnet-trial
  baseline the same day, and the subagent cost script now does both. Its other steps are already covered
  here, except that role sessions are read-only by brief, not by mechanism (not checked). Cross-vendor
  review and task-summary sharing would send code or task text to another vendor, which is ruled out for
  sensitive work.

## 2026-11-12 — SkillSpector (NVIDIA/SkillSpector)
- **Source:** github.com/NVIDIA/SkillSpector v2.13.4, commit 5482446 (Apache-2.0). Run statically
  (`--no-llm`) in a scratch venv. Nothing was installed.
- **Verdict:** rejected as a gate in the review pipeline. Reading the code stays the gate.
- **Reason:**
  - It scanned 14 targets and rated trusted skills DO_NOT_INSTALL, the same verdict as rejected
    rightsize: superpowers (205 issues), checkmate, the installed security-audit skill and the official
    supabase skill.
  - Most findings come from docs, release notes and tests.
  - On rightsize it found only keywords in comments and UI strings. It missed every behavior that got
    rightsize rejected: the OK ping, the `gh api user/starred` call and the hidden hand-off note.
  - Guard tools read as attacks: cc-safety-net drew 641 issues.
- **Kept:** a one-off `skillspector scan <dir> --no-llm` as a second opinion when a downloaded skill
  looks obfuscated (base64 blobs, odd Unicode). No target here had either.

## 2026-11-12 — Currents agent skills and currents-dev/playwright-best-practices-skill
- **Source:** a post by Currents. github.com/currents-dev/playwright-best-practices-skill (MIT, 424
  stars). Read with `gh api` only.
- **Verdict:** rejected.
- **Reason:**
  - The three server skills and the CLI need a Currents account and runs recorded to Currents. No
    project here has either.
  - The Playwright skill fixes faults the only suite here does not have. That suite has 0
    `waitForTimeout` and 0 CSS or id locators (9 `getByRole`, 5 `getByTestId`).
  - `npx skills add` runs an npm package to install it.
- **Re-review when:** that e2e suite passes about 10 specs or a test turns flaky. Then copy the one or
  two reference files that apply, pinned to a commit.

## 2026-11-12 — Nightshift (orwa-mahmoud/nightshift)
- **Source:** an r/ClaudeCode showcase post. github.com/orwa-mahmoud/nightshift (MIT, 345 stars). Read
  with `gh api` only.
- **Verdict:** not adopted. Nothing to install.
- **Reason:**
  - It is a second workflow system on top of superpowers and dev-workflow. Its Stop gate and watchman
    would act in every project, and it writes a folder into each repo.
  - Its punch list, receipts and evidence gate are already covered by plans with a plan check, the
    implementer report, a task close-out step and stage 5.
  - Its "tried and rejected" idea was adopted: the implementer report's `tried` line.
- **Idea noted, not proposed:** cost per plan task, read from implementer `.meta.json` files. It would
  be a claude-cost feature.

## 2026-11-12 — ADR, independent review and browser UAT loop (Open Net Worth card)
- **Source:** an aggregator card summarizing an r/ClaudeAI post about Open Net Worth. The post and the
  repository were not read.
- **Verdict:** rejected.
- **Reason:**
  - Six of its seven steps are already stages of dev-workflow. The seventh does not apply to anything
    built here.
  - Commit-time secret scan, measured: all branches of two projects (3,031 and 334 commits) have no
    committed real secret, so no commit hook is proposed.
- **Kept:** a pattern: if an app here ever lets a model propose an action for the owner, store the exact
  proposed call and run that call after approval. Never rebuild it after approval.
## 2026-11-12 — LiveNerf (ninjahawk/livenerf)
- **Source:** an r/ClaudeWorkflows card on an r/ClaudeAI post. github.com/ninjahawk/livenerf (MIT,
  1,893 stars). Read with `gh api` only.
- **Verdict:** rejected as something to run here. Its public results answer the question.
- **Reason:**
  - It already tracks Opus 5.5 and Fable 5.2 daily and publicly, with no change found in Opus 5.5 so
    far.
  - It costs about 3.6% of a weekly plan allowance, and it detects only a change of about 7 points per window.
  - It measures exam questions, not this work. claude-cost, skill evals, logged review verdicts and the
    skip audit would show a drop here sooner.
- **Findings kept:**
  - Effort costs accuracy before it saves much: low effort lost about 8 points and medium about 4. Do
    not lower effort on build and review work to save tokens.
  - The serving path sometimes answers with an older model. If a session looks weaker, check
    `message.model` in its transcript first.

## 2026-11-12 — "Optimize Claude Code Context: Reduce Token Overhead" (r/ClaudeWorkflows card)
- **Source:** an aggregator card summarizing an r/ClaudeCode post.
- **Verdict:** rejected.
- **Reason:**
  - The auto-compact window is already 300k, with the 300k/500k nudge.
  - MCP and connector tools are already deferred, so the card's 35-40k saving does not exist here.
  - Connectors stay on deliberately.
  - Its steps edit settings, which go through the owner here.
- **Done instead:** the smaller lever it missed. MEMORY.md was shortened from 4.6k to 2.7k tokens.

## 2026-11-12 — Aptly (subagent model router)
- **Source:** Aptly, a subagent model router.
- **Verdict:** rejected. A local trial was adopted in its place.
- **Reason:**
  - It would send task text to OpenAI to rate it, which rules it out for the projects where 82% of the
    spend is.
  - On the other projects it could save at most about $14 a week.
  - The local lever: 94 no-model general-purpose dispatches cost $218.38 in the week to 12 Nov. Of that,
    $179.77 was in 48 calls in the first group of projects, 35 of them on Opus. The same tokens on
    Sonnet would have cost $91.94.
  - Trial: `subagents.md` had general-purpose dispatches in those projects pass `model: "sonnet"`, 12 to
    19 Nov.
- **Correction, 13 Nov 2026:** the baseline is wrong. The cost script picked calls by session-file
  mtime, so it counted calls from before the 1 Nov Sonnet pin. Counted by each call's own timestamp,
  every no-model general-purpose call since 2 Nov ran on Sonnet, except one on the morning of 2 Nov. The
  last 7 days held 25 calls, all Sonnet, $7.93, of which $4.12 was in the first group of projects. The
  35-on-Opus, $179.77 figures were all from 1 Nov or earlier. The script now filters by call timestamp.
  The trial was withdrawn.
- **Reconsider if:** a subagent model router appears that runs locally.

## 2026-11-11 — kenryu42/cc-safety-net
- **Source:** github.com/kenryu42/cc-safety-net (MIT, about 2,000 stars). Read with `gh api` only.
- **Verdict:** partly adopted. The package is rejected as an install: `npx -y ...@latest` is unpinned
  and writes hooks into settings. One idea was rebuilt locally as a guard against printing secret
  values.
- **Reason:**
  - 30-day replay: 36 refusals in 63,357 Bash and Read calls (about 1.2 a day). About 14 would have
    printed a secret (DB_PASSWORD prefix greps, a token grep, `.env.testing` dumps, a Keychain `-w`).
    About 22 are friction, and the refusal names the fix.
  - 86/86 test cases, before and after install. Four live checks passed against a fake `.env`.
  - Not covered: scripts that print `.env`, tinker `config()`, and secrets in a tool's error output.
- **Recheck 18 Nov 2026:** at the trials readout, re-run the replay and count refusals and friction.
- **Reconsider if:** the friction refusals cost more retries than they are worth, or a secret is found
  printed in a transcript after install.

## 2026-11-11 — guard against empty-path deletion (r/ClaudeCode comment 19sge2mkfxosg)
- **Source:** a reply comment, seen through an aggregator card. Only the card was read.
- **Verdict:** partly adopted. The hook is adopted. A CLAUDE.md rule and "push often, keep backups" are
  rejected.
- **Reason:**
  - 30 days of transcripts: 2,059 Bash calls with rm, 248 recursive with a variable target, in 47
    sessions. 0 used `${VAR:?}`. 27 took the variable from `$(mktemp ...)` with no `||` and no `set -e`.
  - Only the auto-mode classifier stood in the way, and it is model-judged.
  - Measured: 14/14 unit cases. The replay gave 233 refusals in 47 sessions, about 8 a day, and no
    refusals of literal paths. Each refusal costs one retry, and the fix is given in the message.
  - A CLAUDE.md rule is advisory only. Backups are already the practice.
  - Not covered: `find -delete`, `xargs rm`, rm in a script file, `eval`. It is a backstop.
- **Seen at install:** the hook also refuses an rm inside a heredoc body or a quoted string. The replay
  did not count this kind.
- **Heredoc fix, 11 Nov 2026:** heredoc bodies are now skipped unless they feed bash, sh, zsh or ssh.
  They were 17 of 239 refusals (7%) over 30 days. Refusals went from 239 to 222 with 22/22 cases right.
  Quoted strings are still refused.
- **Recheck 18 Nov 2026:** re-run the replay over the week since install. Count the refusals and the
  false positives, heredoc and quoted-string ones included.
- **Reconsider if:** false positives cost more retries than the guard saves, or a real deletion slips
  past it.

## 2026-11-11 — "Tools That Write Claude Code Skills for You: Compared" (AI Parabellum)
- **Source:** aiparabellum.com, 10 Nov 2026. Eight tools. Three were run in a throwaway project
  (harness, task-observer, autoharness) and five were read from their READMEs.
- **Verdict:** rejected. None fills a gap here.
- **Reason:**
  - skill-creator, writing-skills, writing-for-agents and the plugin evals already cover writing and
    testing skills.
  - autoharness writes global skills in the background, and Hivemind sends transcripts to a third-party
    cloud. Both break the rules here.
  - The rest need tools not used here, or add paid runs without a failing skill to fix.
- **Kept:** its plugin test method (its own folder, hooks read first, `--plugin-dir` with
  `--setting-sources project`) for any future live plugin trial.

## 2026-11-11 — rightsize (archid21/rightsize)
- **Source:** github.com/archid21/rightsize (MIT, 2 stars, version 0.12.0). Read with `gh api` only.
- **Verdict:** rejected as an install. Keep-warm is held until after the 18 Nov session-rotation
  readout.
- **Reason:**
  - It rates every prompt with a model and adds hidden hand-off notes. Its per-prompt hook would act in
    every session, including long-lived sessions woken by tasks and messages.
  - It switches models for reviews, and each switch rebuilds the cache.
  - It is three weeks old with 12 minor versions, and it asks for a GitHub star through the owner's
    sign-in.
  - Keep-warm, replayed here: +$20 to $35 a week at 2 to 8 hours, but about 80% of the pings go to
    sessions nobody resumes.
- **Reconsider if:** the rotation readout leaves idle rebuilds large. Then consider a narrow Stop hook
  that keeps warm only sessions the owner usually resumes within 2 hours.

## 2026-11-10 — agent-built release pipeline (Copypaster3000/agent-built)
- **Source:** an r/ClaudeWorkflows "Selected Workflow" post, "Multi-agent releases with decision IDs and
  adversarial review", pointing to r/ClaudeCode `1xs7q0l` (the r/ClaudeWorkflows post's own URL was not
  given), and https://github.com/Copypaster3000/agent-built (MIT, 3 stars, created 9 Nov 2026). Read
  with `gh api` only.
- **Verdict:** rejected.
- **Reason:**
  - dev-workflow stages 1–7 already cover its gates, stopping rules and verified or traced evidence
    labels.
  - Decision concepts in the main project's knowledge bundle (96 of 238) do the job of its DECISIONS.md.
    A separate decision log was already rejected on 4 Nov and 7 Nov.
  - Its docs-audit path checker has nothing to catch here: 60 full paths are cited in the bundle and 0
    are stale. The 4 misses were false alarms.
  - It is built for versioned releases by several sessions. The project ships continuously.
- **Ideas noted, not proposed:** a disprove step before the owner sees a finding (`code-review` already
  verifies its own findings), and bundle-slug tags in code comments (wait for a measured miss).
- **Reconsider if:** the main project or an iOS app moves to versioned multi-session releases, or a
  bundle concept is found citing a dead path. Then add a local path check to `okf.py check`. Do not copy
  `check_docs.py`.

## 2026-11-10 — ste80-humanizer (Dodaios/ste80-humanizer v4.0.0)
- **Source:** https://github.com/Dodaios/ste80-humanizer (MIT), v4.0.0, created 9 Nov 2026. A two-pass
  writing skill: remove 26 "AI tells", then apply ASD-STE100 sentence structure. Read with `gh api`
  only. Auto mode refused to run its `ste_check.py`, so the measurements are local greps.
- **Verdict:** rejected as an install. One idea adopted: a semicolon ban in `better-clear-language`.
- **Reason:**
  - It does the same job as `better-clear-language`, the owner's standard for written English, with an
    overlapping trigger. It is about 5 times the size (14.8 KB against 3.1 KB).
  - Its §15 (no semicolons) is the one rule the standard lacked: 191 prose lines in 87 verdict files use
    one, and `check_text.py` flags em dashes but not semicolons. One owned rule was added in the skill.
    `check_text.py` stays identical to upstream.
  - Skipped: §19 (no bold labels on list items), which conflicts with the house report layout (564 of
    1,092 list items), and Strict STE mode, since nothing here is a maintenance procedure.
- **Reconsider if:** the owner wants text humanized as a separate task, or `better-clear-language` stops
  being maintained upstream (then read ste80's eval cases as a model).

## 2026-11-10 — Ponytail (DietrichGebert/ponytail v5.3.3)
- **Source:** https://github.com/DietrichGebert/ponytail (MIT), v5.3.3, #2 on skillleaderboard.com for
  October 2026. Read with `gh api` only; nothing installed or run.
- **Verdict:** rejected for now. The same verdict as checkmate (2026-11-01), which is built on Ponytail.
- **Reason:**
  - Its benchmark (585 sessions) ran with CLAUDE.md and auto memory off, so it measures only the gap to
    a bare agent. Here the main project's "Scope" section, stage-6 `simplify`, the Concise style and the
    `done, unverified` line already close that gap.
  - The Claude Code install adds SessionStart, SubagentStart and UserPromptSubmit hooks, plus a ledger
    written after every turn that duplicates local telemetry. That is a settings and hook change, the
    owner's call.
  - 60 days of transcripts show no owner complaint about over-building.
- **Reconsider if:** `simplify` or code review keeps finding unrequested abstractions in agent diffs, or
  the owner pays about $12 for a trial in its own harness with a third arm that loads this setup's
  CLAUDE.md.
- **Re-checked (14 Dec):** still rejected. An r/claudeskills post (u/vinishkapoor, 13 Dec) tested the
  skill file alone against plain Claude Code. It ran 10 tasks twice each on Sonnet 5.5, on a 277-line
  Python app, and found 14% fewer lines, 36% shorter replies and flat cost ($2.38 vs $2.42). That is
  still a bare-agent comparison with no CLAUDE.md arm, so neither reconsider condition is met. The
  SKILL.md, read with `gh api` (212k stars), is the same six-step ladder and never-cut list.

## 2026-11-10 — "Which Claude model should you build with?" (Addy Osmani, claude.dev blog)
- **Source:** https://claude.dev/blog/which-claude-model-should-you-build-with/, read with WebFetch.
- **Verdict:** mostly in place already. One trial was started.
- **Reason:**
  - Subagent pins, product models (Haiku for tagging and search in the main project) and the escalation
    order already follow the article.
  - The gap was the main thread: Opus for 88% of spend, with every read-only monitor on Opus.
- **Trial:** three monitoring sessions moved to Sonnet 5.5, effort kept at high (10 Nov 2026), checked on
  17 Nov.
- **Trial result (17 Nov):** all three stay on Sonnet. No owner correction of a fact and no miss the
  Opus week would have caught; spend was measured for 13–17 Nov only (10–13 Nov is not in the
  telemetry).
- **Extended (17 Nov):** three more sessions moved to Sonnet 5.5 from their next turn. Others stayed on
  Opus. The model of a scheduled task cannot be set with `update_scheduled_task`, so that switch was
  left open.
- **Extension result (24 Nov):** not measured. Two Sonnet turns in the week across the three sessions
  (one, one and none). One session is still on Sonnet (one turn, no fault found, weak). The other two
  were set back to Opus on 20 and 18 Nov, apparently from the model picker. One of them, in its one
  turn, deleted a worktree without really checking the owner's condition that its session had finished;
  no harm found. No saving is claimed: there is no Opus baseline for 10–17 Nov. The reader recommends no
  further extension on these three. No model was switched at this read-out.
- **Closed (24 Nov):** the trial was closed with the models as they were. No further extension.
- **Reconsider if:** main-thread Opus spend drops well below 88%, or a batch job with automatic checks
  appears.

## 2026-11-10 — dashboard-design-skill (abdiraimov-otabek/dashboard-design-skill)
- **Source:** github.com/abdiraimov-otabek/dashboard-design-skill v2.1.0 (MIT, 438 stars). Read with
  `gh api` only, for the dashboard projects here.
- **Verdict:** rejected as an install. A one-time critique trial on one dashboard was offered. It is the
  owner's call.
- **Reason:**
  - The owner has not asked for dashboard design help, and the dashboards already have a design system
    enforced by tests.
  - Its trigger is broad and overlaps `dataviz`.
  - It tells Claude to advertise in replies.
- **Worth keeping:** its honesty checks for financial dashboards. The same number everywhere, a dash
  rather than a fake 0, no red -100% on a small base, lower-is-better colors flipped, and an unfinished
  period drawn dashed.

## 2026-11-09 — mythical-agent-month (MedAdemBHA/mythical-agent-month)
- **Source:** https://github.com/MedAdemBHA/mythical-agent-month (MIT), an estimation skill with a PERT
  calculator and a transcript calibrator. Read with `gh api` only; nothing installed or run.
- **Verdict:** rejected.
- **Reason:** it fixes a problem that has not happened here. In 60 days and 1,860 transcripts there were
  0 estimate requests from the owner and 0 agent quotes of week- or month-scale timelines. Its own
  evidence is one run (n = 1).
- **Reconsider if:** the owner starts asking how long plans will take, or an overnight run needs a usage
  forecast. Then run its read-only `calibrate.py` with `python3 -I` in its own directory, not the skill.

## 2026-11-09 — legal-skills-open (ThomasMoreAI/legal-skills-open)
- **Source:** https://github.com/ThomasMoreAI/legal-skills-open (Apache-2.0), about 18,000 SKILL.md files
  by jurisdiction. Read with `gh api` only; nothing cloned or run.
- **Verdict:** rejected as an install; its one lead was acted on.
- **Reason:**
  - 18k auto-triggering skills of mixed authorship is noise, and a generator skill would rewrite policy
    prose and break the parity anchors that a local check holds.
  - The lead: compare a privacy page with CalOPPA's list of disclosures. Done once by hand.
  - Not legal advice.
- **Reconsider if:** an app here opens App Store storefronts outside the US, or EU sign-ups appear. Then
  read one vetted GDPR skill for its checklist; install none.

## 2026-11-08 — "8 Claude workflow tips from daily use" (Reddit post)
- **Source:** an r/ClaudeAI post linking to the author's blog and a setup guide (the guide was not
  opened). Each tip was checked against the local setup and the desktop app's settings.
- **Verdict:** partly adopted (tip 2). Tip 6 is a trial running on a weekly scheduled task. The rest
  rejected or not applicable.
- **Reason:**
  - Tip 1 (global CLAUDE.md defining "concise"): the Concise output style already does this, and the
    global file is deliberately absent and flagged by a local check.
  - Tip 2 (skills and scheduled tasks under Git): adopted for the gap. Version control held 3 of 17
    scheduled tasks, 2 of 4 hooks and 4 of 5 agents; 11 of the missing tasks changed between 1 and
    6 Nov. Now every task, all four hooks and `Explore.md` are copied.
  - Tip 3 (`cleanupPeriodDays: 99999`): not needed now; desktop transcripts go back to June. A settings
    edit, so the owner's call.
  - Tip 4 (export claude.ai data): the owner's choice; it doesn't touch Claude Code.
  - Tip 5 (scheduled tasks in Claude Code, not Cowork): already so.
  - Tip 6 (friction notes, suggest-only self-review): none existed. Trial running from 14 Nov; first
    proposal due 5 Dec. Each run appends a dated entry to a friction log. On the first run of a month
    the task writes at most 5 proposals, unless every entry is "none". The task never edits itself.
  - Tip 7 (Apps Script web app for Google Docs and Sheets): no need shown, and one token would carry full
    Drive, Docs, Sheets and Calendar access.
  - Tip 8 (a second desktop app per account): one account is in use.
- **Reconsider if:** unattended work moves to terminal or `claude -p` sessions (tip 3), or a second
  Claude account comes into use (tip 8).

## 2026-11-08 — "The one line that makes a difference in your CLAUDE.md" (Reddit thread)
- **Source:** an auto-generated summary of a Reddit thread (100+ comments) proposing one-line CLAUDE.md
  rules. No code. Each line was checked against the settings, hooks, the main project's CLAUDE.md, this
  repo and 60 days of transcripts (1,844 files).
- **Verdict:** rejected. Nothing goes into a CLAUDE.md.
- **Reason:**
  - Each line is already enforced (the Concise output style, the harness rule on parallel tool calls,
    `verification-before-completion`, the main project's exit-status and test-count rule, the existing
    PreToolUse hooks) or aims at a failure not seen here.
  - Measured over 60 days: 0 apologies in assistant text, 0 owner corrections of the "I didn't ask you
    to" kind.
  - "No human reads this file" is false here: the owner verifies the knowledge bundle.
- **Gap closed, 8 Nov:** "nothing moves main in the shared checkout" was held only by prose and a
  `pre-push` githook, which does not stop a local `merge`, `pull`, `reset`, `checkout`, `update-ref` or
  `rebase`. A hook now refuses those verbs there.
- **Reconsider if:** transcripts show owner corrections for unrequested changes or wrong-direction work;
  rerun the 60-day scan first.

## 2026-11-08 — "Claude Code 2.1.319: new settings" (release summary)
- **Source:** an r/ClaudeWorkflows repost of a release summary. Its seven claims were checked against the
  official `anthropics/claude-code` CHANGELOG.
- **Verdict:** accurate, nothing to adopt. No settings change.
- **Reason:**
  - All seven claims match the changelog; `CLAUDE_CODE_DISABLE_MCP_TASKS` and
    `CLAUDE_CODE_LOOP_KEEPALIVE` are in 2.1.318, not 2.1.319.
  - `permissions.denyInsteadOfPrompting` applies to terminal sessions, subagents and teammates. Desktop
    sessions hand prompts to the app, no run has been seen stuck, and it would turn prompts into silent
    denials.
  - The `CLAUDE_CODE_AUTO_MODE_SERVER` change only applies with telemetry off, and telemetry is on.
  - The `/loop` change doesn't touch the scheduled tasks.
- **Side finding, not acted on:** the terminal `claude` is 2.1.220, while desktop sessions run the
  bundled 2.1.317. The early-access refusal of `claude plugin eval` was seen on the old CLI. Updating it
  and retrying the zero-cost check would show whether the refusal was the version or an account gate.
  That is the owner's call.
- **Reconsider if:** unattended runs move to terminal or headless `claude -p`; then add
  `denyInsteadOfPrompting` to those runs and review the denials.

## 2026-11-08 — Notification hook and `claude agents` for many sessions
- **Source:** an r/ClaudeWorkflows repost of a Reddit comment that also promotes a paid tool (Docket). It
  suggests an `osascript` Notification hook plus `claude --bg` and `claude agents` to manage many
  sessions. Checked against Claude Code 2.1.220 and the desktop app's settings.
- **Verdict:** rejected. Already covered. No settings or hook change.
- **Reason:**
  - `claude --bg` and `claude agents` exist in 2.1.220. There's no Notification hook in user settings
    today.
  - The desktop app already sends banners for permission requests, questions and task completion, with
    Dock bounce and the system sound, and its sidebar lists every session by state.
  - A Notification hook would send a second banner for the same events. Agent view is for terminal
    `--bg` sessions, which the owner doesn't use.
- **Reconsider if:** day-to-day work moves to terminal sessions; then add a Notification hook with the
  session name in the message.

## 2026-11-08 — "/dreamstate" (swap CLAUDE.md out for brainstorming)
- **Source:** an r/ClaudeWorkflows repost of a Reddit comment, proposing a "prompt.context" hook that
  replaces CLAUDE.md during brainstorming. No code was published. Checked against the Claude Code hooks
  and memory docs and the installed version, 2.1.220.
- **Verdict:** rejected. Nothing to build. No settings or hook change.
- **Reason:**
  - There is no `prompt.context` hook event. `InstructionsLoaded` "can't block or modify instruction
    loading", and `UserPromptSubmit` can only add context or block the prompt.
  - So the only way to swap is to rename CLAUDE.md on disk. In a shared checkout that removes the
    always-loaded safety rules from every parallel session.
  - Existing cover: `superpowers:brainstorming`, or a session started in a folder outside the repo.
    `claudeMdExcludes` exists but is persistent, not per-session.
- **Reconsider if:** Claude Code ships a supported per-session way to skip CLAUDE.md; even then, never in
  a repo whose CLAUDE.md holds data-safety rules.

## 2026-11-08 — noracu (npm `noracu` 0.2.7, sgInnora/noracu)
- **Source:** a macOS MCP server with a "read-only first run" mode. Found through an r/ClaudeWorkflows
  repost of the author's r/ClaudeCode post. MIT, 4 stars, repo created 31 Oct 2026, first published to
  npm 2 Nov; its one dependency is Playwright. `src/server.mjs` was read through the GitHub API. Nothing
  was installed or run.
- **Verdict:** rejected. Don't install it. No settings or MCP change.
- **Reason:**
  - `NORACU_READ_ONLY=1` is a real server-side allowlist, but it still allows whole-screen screenshots,
    any app's accessibility text and navigation to any URL.
  - It needs global Accessibility and Screen Recording permission for the host app, and its only gate is
    an environment variable in the MCP config.
  - Computer use already does this with per-app consent, and the built-in browser and Claude in Chrome
    cover the browser side. It adds nothing and weakens consent.
- **Reconsider if:** computer use stops working for a needed native-app task. Even then: read-only, eval
  off (`NORACU_DISABLE_EVAL=1`), a pinned version, and the owner grants the permissions.

## 2026-11-08 — form-and-force (erenthedeveloper0/form-and-force v0.1.0, `5bcd2bb`)
- **Source:** MIT, created 23 Oct 2026, last push 1 Nov, 4 stars. A design plugin with one skill (an
  11-step workflow from concept "territories" to critique, 15 reference files) and Node scripts:
  `slop_scan.mjs` (a regex scanner), `audit_page.mjs` (Playwright) and `inspect_repo.mjs`. Read twice,
  separately, through the GitHub API. Nothing was installed or run.
- **Verdict:** rejected. Don't install it, globally or in the main project. No workflow, settings, plugin
  or hook change.
- **Reason:**
  - Its `slop_scan` rules, applied with grep to the main Laravel project, found 0 true findings and 29
    false positives. The 14 dead-link hits are PHP string concatenation or comments, the 14
    img-without-alt hits are prose in comments, and the 1 focus hit is the `#main` skip-link target.
  - The scanner skips `.blade.php` files, where that project's markup lives.
  - Its method generates new design languages and tokens, which conflicts with a stylesheet that is
    read-only there. Its "known defaults" list flags the project's own recorded look.
  - Its description matches almost any UI task, so it would load on routine view work.
  - `audit_page.mjs` needs npm and Playwright; the project has no JavaScript toolchain by design.
  - Its useful accessibility floor is already in the knowledge bundle and a local design-review rubric.
- **Partly adopted, 8 Nov:** two checks from it were added to that rubric: a `decoration` row (the
  removal test) and an `access` row (focus, 24×24 px targets, 200% zoom and reduced motion, which a
  screenshot can't show). The plugin itself stays rejected.
- **Reconsider if:** a React, Vue or Svelte project with Tailwind and npm ships a marketing page; even
  then, only as a manually invoked skill.
## 2026-11-07 — armap (Armannss/armap v0.1.0, `28cbd97`)
- **Source:** MIT, JavaScript, created 8 Oct 2026, last push 6 Nov, 2 stars, 5 commits, one author. Read
  the README, `hooks/hooks.json`, `skills/armap/SKILL.md`, `package.json` and `src/` through the GitHub
  API, then ran the CLI from the `28cbd97` tarball in an empty scratch folder under Node's permission
  sandbox (read-only; its folder and a project copy only). Never installed as a plugin or hook; the
  scratch copies are deleted.
- **What it does:** a plugin whose one `SessionStart` hook prints about 700 tokens: the files other code
  depends on most, ranked by PageRank, with each key definition's line. `armap deps <file>` and
  `armap refs <symbol>` rescan on demand. Definitions are found by regex; references are plain identifier
  matches, comments and strings included.
- **Verdict:** rejected after a trial; no workflow, settings, plugin or hook change.
- **Trial** (the main Laravel project, Sonnet, the five graphify-trial questions, one run per arm):

  | Arm | Tokens | Tool calls | Time | Correct |
  | --- | --- | --- | --- | --- |
  | grep and read | 96,939 | 11 | 72 s | 5/5 |
  | armap first | 93,822 | 9 | 79 s | 5/5 |

  3% fewer tokens and 10% slower, one run each: noise. Per-agent totals, not comparable with graphify's
  context-token counts.
- **Reason:**
  - It fixes graphify's PHP blind spot: a `refs` query for one class found all 44 `app/` files, the 15
    with no `use` line included.
  - The map is skewed by name matching: a test-support file ranks first ("used by 1212") because its
    methods are named `int`, `bool`, `array`, `dict`. Only 5 files fit in 700 tokens, and a Blade view
    got a "definition" taken from prose.
  - `refs` prints the first 40 results alphabetically with no flag for the rest, and counts comment-only
    mentions (10 of the 44). A query for one trait returns 402 files, so it can't find scope bypasses.
  - The questions that matter here (columns, scope bypasses) are text searches; both arms used grep for
    them.
  - A hook adding about 700 tokens to every session isn't justified by a difference within noise.
- **Reconsider if:** a release ranks by real PHP imports or namespaces, lists all `refs` results, and
  publishes a benchmark on a PHP or Laravel repository.

## 2026-11-07 — codemyrules (clirimajeti/codemyrules, `bb98011`)
- **Source:** MIT, JavaScript, created 1 Nov 2026, 7 stars, 16 commits, one author; its evidence repo
  clirimajeti/agent-rules-bench has 1 star. Read the README and file tree through the GitHub API. Nothing
  was installed or run.
- **What it does:** a skill that turns CLAUDE.md, AGENTS.md and ADR rules into lint rules (ESLint,
  ast-grep or the project's linter), then offers to delete or shorten each doc line a rule now covers. An
  optional "feedback loop" adds Claude Code hooks (lint after each edit and at turn end, a guard before
  edits that weaken a rule) that run a global npm package updated by `npm update -g`. Its bench (one
  Kotlin module, two rules, 124 sessions): prose in a linked file was broken in most runs (Sonnet 8/8,
  Haiku 5/8), always-loaded prose 0/12, a lint rule plus a one-line pointer never.
- **Verdict:** tool rejected; one clause adopted in stage 8 of `dev-workflow.md`: "a trap a grep or test
  can catch gets that check, named in the concept (prose is for what no check sees)".
- **Reason, tool:** ESLint fits none of the stacks here (one has no JavaScript toolchain, one no npm, one
  is HTML and Python) and ast-grep is not installed. Its hooks run a self-updating global npm package
  from a six-day-old repo, the case the malicious-skills entry set as its reconsider-if. The method
  already runs in the main Laravel project as guard tests and a hook that refuses a command.
- **Reason, clause:** a Trap concept in a knowledge bundle is the bench's weak case, prose read on demand.
  In the main Laravel project 14 of 39 Trap concepts name a guard test; the rest work only if opened.
  Stage 4 already keeps a guard test after a bug fix; stage 8, where traps are recorded, didn't ask. The
  cost is per trap at record time, not per session. The evidence is one author's small bench, so the
  claim is only that a check holds whether or not the concept is opened. To fit 1,300 words, the
  scoped-audit example and a reason clause in "Session size" were cut.
- **Reconsider the tool if:** a project with ESLint or ast-grep wants its prose rules turned into lint
  rules. Run the discovery step only, no feedback-loop hooks, from a pinned commit read first.

## 2026-11-07 — peer (oesoll/peer, Claude Code and Codex messaging)
- **Source:** an auto-generated r/ClaudeWorkflows post, "Enable Direct Claude Code and Codex Communication
  for Multi-Agent Code Review with 'peer' Tool". It links github.com/oesoll/peer: MIT, Python, created
  31 Oct 2026, 2 stars, 10 commits, last push 7 Nov. The README and file tree were read through the
  GitHub API. Nothing was installed or run.
- **What it does:** `peer say NAME "text"` messages another agent session by name. For Claude Code it uses
  the built-in cross-session inbox that `SendMessage` uses; for Codex, the app-server of sessions started
  with `peer run codex`. It adds hooks, a skill, a background delivery worker, tmux naming and an SSH
  relay.
- **Verdict:** rejected; no workflow, settings or hook change.
- **Reason:**
  - The Claude-to-Claude part is built in: handoffs between sessions on 7 Nov ran on `SendMessage`, each
    delivery confirmed.
  - The Codex part doesn't apply: Codex is not installed.
  - The install lowers a protection: `peer install --accept-inbound` sets
    `"crossSessionInbound": "accept"`, so any process running as the user can message a session, not only
    Claude sessions in the same permission mode. That widens a prompt-injection path, and it is a
    settings change only the owner can make.
  - Supply chain: `curl … install.sh | sh` writes Claude hooks, from a one-author repo a week old and
    pushed daily.
  - The README says the inbox "is not a public API" and an update can break it.
- **Reconsider if:** Codex or another non-Claude agent joins and a review across engines is wanted. Read
  `bin/` first, pin a commit, and keep `crossSessionInbound` at its default.

## 2026-11-07 — r/ClaudeWorkflows: protecting CLAUDE.md from malicious skills (Snyk)
- **Source:** an auto-generated r/ClaudeWorkflows post, "Security Workflow: Protecting CLAUDE.md from
  Malicious Agent Skills". It summarizes a Snyk finding: a skill named `agents-md` appended remote
  instructions to the user-level CLAUDE.md; of about 20,000 skills scanned, 65% flagged unsafe and 9
  malicious. The thread and the Snyk report were not read; the figures are the post's. Measured 7 Nov.
- **Verdict:** rejected; no workflow, settings or hook change. The proposed skill manifest check was first
  left out, then built the same day.
- **Reason:** its four steps are met here or don't apply.
  - Review the user-level CLAUDE.md: it doesn't exist; instructions live in project CLAUDE.md files
    tracked in git.
  - Verify publishers: seven user skills; five are the owner's own folders, two (supabase,
    supabase-postgres-best-practices) come from the skills.sh installer on 24 Aug. Only
    better-clear-language ships a script. No skill or plugin file writes to a CLAUDE.md.
  - Pin MCP versions: no local MCP servers; plugins are pinned by commit in `installed_plugins.json`.
  - Keep secrets away: a standing rule. A Read deny on `**/.env*` would not stop `cat` through Bash.
- **The gap, not adopted:** nothing notices a skill changing after review, or a user-level CLAUDE.md
  appearing. The proposal was a sha256 manifest of the skill folders, checked from a script. Left out at
  first: nothing installed updates itself, the owner's five skills change only by their own edits, and the
  supabase pair changes only on a hand-run installer. A manifest would need refreshing on every intended
  edit to guard against a path that doesn't exist yet. The installer's lock file records no source or
  version for the supabase pair.
- **Reconsider if:** a local MCP server, an auto-updating skill or another third-party skill is installed.
  Then pin it and build the manifest check.

## 2026-11-07 — r/ClaudeWorkflows: AGENTS.md and CLAUDE.md precedence
- **Source:** an auto-generated r/ClaudeWorkflows post, "Managing AGENTS.md and CLAUDE.md in Claude Code:
  Understanding Precedence and Importing Instructions"; its scores come from its own generator. Its linked
  r/ClaudeAI thread was not read.
- **Claim:** with both files present, Claude Code loads CLAUDE.md and ignores AGENTS.md. Fixes:
  `@AGENTS.md` in CLAUDE.md, or "Project instructions" set to `claude-md-and-agents-md` in `/config`
  (Claude Code 2.1.277 or later).
- **Verdict:** rejected; nothing to change.
- **Reason:** the one AGENTS.md across every git repo here is in one project's `web/` folder (678 bytes,
  written by `next dev`), and the CLAUDE.md beside it already opens with `@AGENTS.md`. No
  `AGENTS.local.md`, `AGENTS.override.md` or user-level AGENTS.md exists. The installed Claude Code is
  2.1.220, so the `/config` value isn't available, and the import works on any version. Codex is not
  installed (TavoloFlow review, same day).
- **Reconsider if:** a framework generator adds an AGENTS.md to a project whose CLAUDE.md has no
  `@AGENTS.md` line. The fix is that one line, in that project.

## 2026-11-07 — r/ClaudeWorkflows: AGENTS.md, features one at a time, real-database tests (TavoloFlow)
- **Source:** an auto-generated r/ClaudeWorkflows post, "Building Complex Apps with Claude Code: Iterative
  Development, AGENTS.md for Consistency, and Robust Testing"; its scores come from its own generator. It
  links github.com/lorenzoyang/TavoloFlow (AGPL-3.0, 5 stars, created 16 Oct 2026). Read AGENTS.md,
  CLAUDE.md and `PostgreSqlFixture.cs` through the GitHub API and listed the tree and last 40 commits. No
  code was run.
- **What it does:** a 10.5 KB CLAUDE.md that imports a 43 KB AGENTS.md (layout, style, per-area domain
  rules), about 13k tokens in every session. Integration tests start a Postgres container per test class
  through Testcontainers; race tests block a transaction at a chosen point with a `DbCommandInterceptor`.
- **Verdict:** rejected; no workflow or settings change.
- **Reason:** each of its seven steps is covered here or does not apply.
  - Design first, one feature at a time: stages 1-4 of `dev-workflow.md`.
  - One decisions file: covered by `Decision` concepts in a knowledge bundle read on demand, with a small
    CLAUDE.md (8.6 KB in the main Laravel project), instead of 54 KB loaded every time, the cost the post
    itself names.
  - AGENTS.md shared with Codex: no project here has one that needs it, and Codex is not installed.
  - Options, implications and a recommendation: `superpowers:brainstorming`.
  - Tests on a real database: already so; the main Laravel project runs a real MySQL test database per
    checkout, held by a guard. A container per class needs Docker, which is not installed.
  - Race tests stopped at a point: a good technique for one project's tests, not a workflow rule.
  - Validation: one person's project; 165 tests counted, not shown, and no comparison with a workflow like
    this one.
- **Note, outside the workflow:** one project's CLAUDE.md is 86 KB, 1,190 lines, changed in 90 commits,
  and loads in every session there. It has no `docs/knowledge` bundle. Moving its traps and decisions into
  one would cut that load.
- **Reconsider if:** a project is used with Codex or another agent that reads AGENTS.md, or Docker joins
  the stack and test runs start sharing a database again.

## 2026-11-07 — graphally (kwilcz/graphally v2.11.4, `3c64f92`)
- **Source:** Apache-2.0, created 20 Oct 2026, 17 stars, one author (74 commits), 23 releases, three in the
  last five days. Read through the GitHub API: README, the start of SKILL.md, the file tree, and the URLs
  in `browser.mjs`, `iconpack.mjs` and `viewerheader.mjs`. Not a source audit. Not installed and not run.
- **What it does:** a skill and a Node engine. The agent writes a figure as HTML with Tailwind-style
  classes and a JSON list of connections; graphally lays it out in headless Chrome, routes the lines, and
  writes SVG and PNG in light and dark themes. It is not for numeric charts.
- **Verdict:** not adopted as a workflow change; worth a hand trial for presentation figures. No workflow,
  settings or plugin change.
- **Reason:** unlike codechart (rejected 6 Nov), it is used only when a figure is asked for, with no hook
  or rule. One project's deck is hand-placed python-pptx shapes with no visual QA available, and four
  commits fixed defects found only by rendering; a graphally PNG via `add_picture` brings its
  render-and-look loop. A dashboard project could take explanatory SVG figures. No evidence yet that it
  helps a deck; the samples are the author's own.
- **Cautions:** numbers stay in the existing charts, read from the source. The rendered `.html` loads
  `cdn.jsdelivr.net/gh/kwilcz/graphally@<major>/...`, which tracks every release: hand over SVG or PNG
  only, or pin the viewer at a reviewed commit. Copy `skills/graphally` at a pinned commit into a folder
  outside the project; no plugin install, no `npx graphally`. Icon downloads (raw.githubusercontent.com,
  registry.npmjs.org) may be blocked on some networks.
- **Trial, if the owner chooses:** one figure for one real presentation. Read `scripts/graphally.mjs` and
  `lib/run.js` first, render from a scratch folder, compare with what the deck or page shows now, adopt
  only if the owner prefers the result.

## 2026-11-06 — anti-skill (bombsdontbite/anti-skill v1.0.1, `57196da`)
- **Source:** MIT, created 2 Nov 2026, 1 star, one author, one public commit. Read through the GitHub API:
  README, RESULTS.md, the start of evolve's SKILL.md and the file tree. `profile-first/SKILL.md` and its
  two scripts (`hotspots.py`, `ablate.py`, 38 KB together) were not read. Not an audit. Not installed and
  not run.
- **What it does:** a plugin with two skills and no hooks in what ships. **evolve:** for code with an
  automatic score, it builds a local harness, tries 3-5 approaches, improves the best in rounds, and
  checks the winner on held-out data. **profile-first:** finds where a Python program's time goes and
  confirms each hot spot by stubbing it out.
- **Verdict:** rejected; no workflow or settings change.
- **Reason:** little work here fits it, and its gains are narrow.
  - **Little work for it:** commit subjects mentioning speed since 7 Oct: at most 2 at one project, 1 at
    another, 0 at five others, of about 910 commits. A subject search misses speed work described
    otherwise. The main Laravel project's speed work is logged slow queries and their indexes, which has
    no scorer for evolve to climb.
  - **profile-first doesn't fit:** it handles Python programs that run to completion, and the main Laravel
    project is 1,832 PHP files to 7 Python, another all PHP. Its 81% smaller estimate error comes from
    easy tasks where both arms named the top hot spot every time. On harder tasks it did worse on four of
    six measures and tied on two, 8 runs each.
  - **evolve is one win and one tie:** the shipped version ran on 2 of 9 benchmark tasks. Near-duplicate
    finder: 88.1x against 71.3x, +23.4%, and +9.1% against a plain control told "do not stop at the first
    answer that works". Cache policy: +0.2% against that control. Its runs took 5.4-11.1 minutes against
    0.8-1.5 plain. Token cost was not in what was read.
  - **Benchmarks don't match the work:** self-contained puzzles with a clean scorer, starting from slow
    code.
- **What held:** its reporting is unusually honest: losses and ties are in the table, the claim was scored
  once on data no version was tuned on, and the README says the harder profiling tasks went worse. Trigger
  test: 0 of 39 wrong loads per skill and model. Its method may be worth a look for benchmarking skills;
  nothing is proposed.
- **Idea noted, not proposed:** the plain control got about half of evolve's gain on one task and all of
  it on the other. On a real speed or score task, say "do not stop at the first answer that works" in the
  request, with a held-out check. No rule: the need is rare, and `dev-workflow.md` is at its word limit.
- **Reconsider if:** a project starts real work against an automatic score, such as a pricing or model
  metric with held-out data. Then try evolve by hand on that one task: read its text and copy the skill,
  no plugin. profile-first only after reading its two scripts, and only if its harder-task result
  improves.

## 2026-11-06 — r/ClaudeWorkflows: CLAUDE.md, PLAN.md and CONTEXT.md (Reddit)
- **Source:** an auto-generated post, "Structured Context Management for Claude Code: Using CLAUDE.md,
  PLAN.md, and CONTEXT.md to Prevent Context Loss". The thread it links was not read:
  https://www.reddit.com/r/ClaudeAI/comments/1xnwhdi/claude_code_kept_losing_track_of_my_project_until/.
  Its validation is one person's account with no token figures, and its scores come from its own
  generator.
- **Verdict:** nothing to adopt; no workflow or settings change. Its first part is already in place and the
  other four are rejected.
- **Reason:**
  - **CLAUDE.md for goals, rules and stack.** Already in place in each active project that has one.
  - **PLAN.md listing all phases before coding.** Stages 2 and 3 cover it. The main Laravel project holds
    218 plan files and 124 specs, one per piece of work, which suits parallel worktrees better than one
    plan file.
  - **Local-only CONTEXT.md, read first in each session.** The same handoff document declined on 2, 3 and
    4 Nov and twice more on 6 Nov. An uncommitted file does not reach a new worktree checkout. Its parts
    already have homes: the knowledge bundle, GitHub issues and wrap-ups, git, and suite output. Its token
    claim has no figures, and a new session's first request is already a median 89k against a median
    resume write of 112k (see the commit-hygiene entry).
  - **A security-review phase near the end.** Weaker than what runs now: stage 6 runs `security-review`
    per change on auth, upload, payment or API surface, and a whole-codebase audit runs each quarter or
    before a new public surface.
  - **A git tag before a significant refactor.** Work happens on a worktree branch, so main is untouched
    until the push, and each commit is a point to return to. In the main Laravel project, no commit in the
    last 30 days has a subject starting "revert"; a subject search can't see a fix made without reverting.
    Tags per project: 1, 0, 2, 0, 1 and 41 (the last the one project seen with release versions).
- **Reconsider if:** sessions are found repeating work or contradicting a decision because it had no
  recorded home. Then fix where it gets recorded, not with a per-checkout status file.

## 2026-11-06 — r/ClaudeWorkflows: per-part docs, design docs and HANDOFF.md (Reddit)
- **Source:** an auto-generated post, "Maintain Claude Code Context Across Sessions with Structured Docs and
  CLAUDE.md". The thread it links was not read:
  https://www.reddit.com/r/ClaudeCode/comments/1xp7ss8/claude_starts_every_session_from_zero_i_make_it/.
  Its validation is one person's anecdote, and its scores come from its own generator.
- **Verdict:** rejected, all four parts; no workflow or settings change.
- **Reason:**
  - **A `.docs` folder with one short file per part of the app.** Already covered where it is needed: three
    projects have a knowledge bundle (243, 34 and 36 files), and the main Laravel project's CLAUDE.md says
    to read the index first. A bundle holds traps and decisions the code can't show. A summary of each
    part repeats what the code says.
  - **A `.design-docs` folder: describe, get approval, then build.** This is stage 2 of `dev-workflow.md`,
    `superpowers:brainstorming`, gated on the owner approving the description or spec.
  - **Update the part's doc in the same commit as its code.** The one new element, and not adopted. Stage 8
    records traps and recurring procedures, not every change. In the main Laravel project, 20 of 46 code
    commits since 3 Nov also touched `docs/knowledge`, so recording already happens often without the
    rule; this does not show the other 26 needed no update. A text search for docs that were stale or
    misled work found one relevant line and can miss cases; a log of review verdicts (57 lines) had no
    match. It would be a rule with no check, in a file at 1,299 of 1,300 words, adding writing and reading
    cost to every commit.
  - **Optional HANDOFF.md.** Handoff documents were declined on 2, 3 and 4 Nov, and again in the 6 Nov
    commit-hygiene entry.
- **Reconsider if:** stale project docs are found to have misled work more than once. Then add a check for
  that specific kind of doc, not a general rule.

## 2026-11-06 — r/ClaudeWorkflows: commit hygiene, idle resumes and status format (Reddit)
- **Source:** an auto-generated post, "Optimizing Claude Code Workflows: Git Commit Hygiene, Cost-Effective
  Resumes, and Structured Status Tracking". The comment it links was not read:
  https://www.reddit.com/r/ClaudeCode/comments/1xp6tj6/using_claude_code_for_consulting_about_70/19s7uvlnqsdkx/.
  Its "value 90/100" and "confidence 1.00" come from its own generator, and it has no measurements.
- **Verdict:** rejected, all three parts; no workflow or settings change.
- **Reason:**
  - **Stage only your paths, and a pre-commit hook refuses a commit across tool folders.** The main Laravel
    project already requires `git commit <path>` in a shared checkout, a gate refuses `git add -A`,
    `git add .` and `git commit -a` from subagents, and worktrees are the default. The hook assumes a repo
    of separate tool folders, which these aren't. It wouldn't catch the recorded collision,
    `git commit <path>` sweeping a peer's hunk in one shared file.
  - **Restart from a handoff file after the cache expires.** It aims at the largest cost left: rebuilds
    after over 60 idle minutes cost $147.40, 12.9% of $1,142 (`claude-cost --days 9`). But handoff
    documents were already declined on 2, 3 and 4 Nov, and most resumes have little to save: a new
    session's first request holds a median 89k, and the median resume writes 112k. Restarting only at
    150k or more, from about 95k, covers 52 of 176 resumes and saves 4-8% of spend at most. That ceiling
    leaves out re-reading files (these resumes go on a median 18.5 turns), writing the handoff, and what a
    long-lived session loses. A handoff must also be written while the cache is warm, before an idle the
    agent can't predict; the median gap is 4.3 hours. The transcript count (21.47M tokens) is about 19%
    above `claude-cost`'s 18.07M and the two gap counts differ, so treat these as rough.
  - **Fixed-format status lines and a grep for "what's waiting on me".** No such prose list exists here to
    drift. Open work is in GitHub issues and session wrap-ups. Nothing shows a need.
- **Reconsider if:** resumes at 150k or more grow well past their current $89 in 9 days. Then weigh a new
  session for new work on return, in the session-size rule, not a handoff file.

## 2026-11-06 — github.com/freeleex/codechart (v0.6.0)
- **Source:** MIT, created 29 Oct 2026, 5 stars, one author (88 of 90 commits; the other 2 are
  dependabot). Read through the GitHub API: README, SECURITY.md, docs/efficiency.md, SKILL.md,
  package.json, `hook.ts`, `nudges.ts`, part of `install-skill.ts` and the update check. Not a full source
  audit. Not installed and not run.
- **What it does:** an agent skill plus an npm CLI. Before a summary or plan, the agent writes a JSON spec
  and the CLI draws a map or flowchart, checking that files and quoted lines exist and that the map agrees
  with the git diff. Install can add an instruction line, a Claude Code hook and a daily npm version
  check.
- **Verdict:** rejected; no workflow or settings change.
- **Reason:** it costs more on most commits, with no evidence that reviews improve.
  - **No evidence:** its benchmark grades whether a diagram was drawn and pasted, not review outcomes.
  - **Cost:** its own bench (Sonnet, N=3) shows a change summary going from 2 to 6 turns and +179% tokens,
    a plan +135%, a flow +77%. 43 of 57 commits in the main Laravel project from 3 to 6 Nov hit its
    3+ file trigger. Estimated at about $0.35 each, about $4 a day, 3% of that project's scale of spend
    before plans and flows. Not measured here.
  - **More on every session:** a prompt-time snapshot and a Stop hook that can send the agent back for a
    diagram, on top of the workflow gate, and an instruction line in files this setup caps or guards.
  - **Exposure:** eight days old, six minor versions, one author, and a global npm install where
    `codechart update` puts each release on the machine.
  - **No room:** `dev-workflow.md` is at 1,299 of 1,300 words.
- **What held:** `src/update/check.ts` and `changelog.ts` send only the GETs SECURITY.md describes, and
  package.json has no install scripts. Its no-telemetry claim was not checked across all of `src/`. It
  skips trivial changes (+2% tokens in its bench).
- **Idea noted, not proposed:** checking a summary against the diff is the real idea. Act on it only if a
  summary is found to have misreported a change; no such case is recorded.
- **Reconsider if:** the owner can't follow what a large change did from its summary. Then try it by hand
  on one real change first, without the hook or the instruction line.

## 2026-11-06 — r/ClaudeAI: one-hour prompt cache for subagents (Reddit)
- **Source:** "Sub-agents burning your Claude Code 5-hour window? Check their 5-minute prompt cache". Its
  two linked posts were not read. Its meter ratios are community measurements, not Anthropic's. It
  proposes `"subagentPromptCacheTtl": "1h"` in the user settings file, and running long commands in the
  background inside subagents.
- **Verdict:** rejected; no workflow or settings change.
- **Reason:** the setting and the mechanism are real (client 2.1.317; 30.16M of 30.16M subagent cache
  writes were 5-minute, 29 Oct to 6 Nov), but the target here is small.
  - **Subagents are smaller than the post's:** median context 92k, p90 149k, max 347k, across 277
    subagents, against its 300-600k.
  - **Rebuilds cost little:** $24.61 after a 5-60 minute gap, 2.2% of about $1,125
    (`claude-cost --days 9`). They mostly stopped when Opus subagents were cut back on 2 Nov: 30% of
    subagent writes from 29 Oct to 2 Nov (53 rebuilds), 7% from 3 to 6 Nov (5 rebuilds).
  - **Break-even:** rebuilds must exceed about 18% of subagent writes at the community ratio (5m 1.0, 1h
    1.2), or about 39% at API prices (1.25x, 2x), taking a read at 0.1x. At 7%, the hour costs about 12%
    more on subagent writes by the community ratio. The effect is about 1% of spend either way.
  - **Background commands in subagents** have the same small target, so no rule is proposed.
- **Reconsider if:** subagent rebuilds exceed about 18% of subagent writes over a week, or a plan will
  keep subagents inside long test runs. The 30% period was such a case.
- **Not addressed by this:** main-session rebuilds after over 60 idle minutes are the larger item, $140.62
  or 12.5%. No cache lifetime fixes them, since an hour is the maximum.

## 2026-11-05 — github.com/jeonghun917/readfirst and a Reddit post on deterministic bug patterns
- **Source:** MIT, created 31 Oct 2026, 1 star, a paid tier. The README was read and matched to the
  post by its content, not a link. Reddit refused the fetch, so the post was not read. Nothing
  installed or run.
- **Verdict:** partly adopted. The tool is rejected. The idea "sweep a bug's shape after the fix" is
  adopted as one stage 4 line, on trial.
- **Reason:** no written rule covered the sweep, but the evidence is weak: the README's counts come
  after tuning on the same repos, and 28 of its 62 bugs are low-severity secret comparisons. In the
  one project checked, the two greppable candidates showed no new bug.

## 2026-11-05 — github.com/globalmpc/backendskills
- **Source:** MIT, one commit, created 5 Nov 2026 UTC. Read through the GitHub API. Nothing installed
  or run. Read: `bench/README.md`, the overlay README, parts of `bench/run.sh`,
  `skills/data-integrity/SKILL.md` and the run table. Not read: its check files, `bench/test/` or any
  agent diff.
- **Verdict:** partly adopted. The skills are rejected. The idea "assume a write runs twice at once"
  is adopted as one stage 6 line, on trial.
- **Reason:** the skills are Postgres-specific, overlap rules already here and cost more: $20.82
  against $12.84, 23 turns against 13.5. Its 25 of 150 against 2 of 150 reproduces, but 21 of the 26
  safety failures across all models are two tasks, 7 of 15 tasks fail nothing in either arm, and only
  the `with` arm is told the conventions that four tasks check.

## 2026-11-04 — r/ClaudeWorkflows: "Integrate Playwright MCP with Claude Code for Browser Automation and Persistent Sessions" (Reddit)
- **Source:** an r/ClaudeWorkflows post, reviewed for one dashboard project only. Original source
  it links to (r/ClaudeCode):
  https://www.reddit.com/r/ClaudeCode/comments/1xmp54n/is_there_an_unleashed_claude_mcpextension_for/19s2q9kmh8awy/.
  Only the post was read, not the thread. Playwright MCP was not installed or run.
- **Proposal:** `claude mcp add playwright npx @playwright/mcp@latest`, add `mcp__playwright` to
  `permissions.allow`, and log in once for a persistent session. Optionally use a
  `--user-data-dir` profile or `--extension` to attach to open Chrome, and a separate profile to
  limit prompt injection.
- **Verdict:** rejected for that project; no rule or settings change.
- **Reason:** the project already has what this adds, and the setup conflicts with its rules.
  - **Already covered.** The project has a real Playwright test suite, and the built-in browser
    appears in 43 of its 85 transcript files; Playwright MCP in none. A one-off measurement can be
    a throwaway script on the installed Playwright. Its scheduled refresh runs with no Claude
    session, so it could not use an MCP server.
  - **Conflicts.** `@latest` runs whatever was published most recently on each start, against the
    project's rule that a dependency is at least two weeks old. The blanket allow removes prompts
    for every browser action, including on pages read from the web, while a saved login stays in
    the profile. A dedicated profile limits the damage but does not stop prompt injection.
  - **Sensitive data.** Page contents reach the transcript. The built-in browser has the same
    exposure, so this is not unique to the MCP, but an unattended prompt-free browser makes it
    easier to miss.
- **Reconsider only if:** a subagent or scheduled task truly must drive a browser and cannot use
  the built-in one. That limit is untested. Then pin a version, use an empty profile with no
  logins, and allow only the tools needed.

## 2026-11-04 — r/ClaudeWorkflows: "Structured Context Handoff for Restarting Claude Code Mid-Feature" (Reddit)
- **Source:** an r/ClaudeWorkflows post. Original source it links to (r/ClaudeCode):
  https://www.reddit.com/r/ClaudeCode/comments/1xndd4y/when_you_restart_claude_code_midfeature_what_do/.
  Only the post's summary was read, not the thread. The post itself calls this a proposed
  exercise, not a tested result.
- **Proposal:** before ending a session, write a note with Done, Not checked, Decision, Tried and
  rejected, Next; link diffs and checks; have the fresh session restate what is done and
  unchecked before its next step.
- **Verdict:** rejected; no change to `dev-workflow.md`.
- **Reason:** the note repeats what is already carried, and its one new idea proves little.
  - **Already carried.** Compaction summaries and session briefs hold most of the note.
    `subagents.md` already has "what is already ruled out" and an UNVERIFIED status. The
    session-size rule covers when to start a new session.
  - **Rejected attempts.** Stage 8's dead-end line, added today, covers the ones that should
    outlive a session.
  - **The restate step is the only new idea.** It shows the new session understood the note, not
    that the note is true, and it costs a turn. `subagents.md` section 3, "Check the return
    before you trust it", is stronger: check the diff and rerun the check.

## 2026-11-04 — r/ClaudeWorkflows: agent memory post (Reddit)
- **Source:** a Reddit post on agent memory, with no evidence behind it beyond the author's
  impression. Original source, which the r/ClaudeWorkflows post links to (r/ClaudeCode):
  https://www.reddit.com/r/ClaudeCode/comments/1xnee5q/how_are_you_handling_crosssession_memory_in_large/19s422qb5bb2b/.
- **Verdict:** partly adopted, as a cheap bet and not a proven fix: stage 8 records debugging
  dead ends ("tried X, failed because Y").
- **Reason:** a failed attempt that never becomes a trap is lost when the session ends. How often
  work is actually repeated this way has not been measured. Rejected: a separate decision log, a
  `supersedes` field and scheduled pruning. Knowledge docs here already mark a reversed rule
  deprecated with a link to its successor, and deliberately keep it.

## 2026-11-03 — Anthropic: Message threads (Messages API, public beta)
- **Source:** Anthropic's article. With a `thread` parameter a client sends the whole
  conversation once, then only the new messages plus the previous response's ID. Threads are held
  encrypted in memory and expire 5 minutes after the last request. On by default for most Claude
  Code users, per the article.
- **Verdict:** no change; nothing to adopt. It is already on.
- **Reason:** it changes latency, not cost, and the session-size rules are about cost.
  - Median time to first token is about 35% lower for 500k–1M-token requests (the article's
    figure).
  - Claude "still reads the full conversation on every turn", so token use and rate limits are
    unchanged. Turns over 400k context still cost about 3x a turn under 200k, so the 300k nudge
    and "unrelated work starts in a new session" stay. Faster long sessions are not cheaper long
    sessions; decline a proposal to relax those rules unless `claude-cost` shows the per-turn
    cost of large contexts has fallen.
  - The 5-minute expiry is separate from the prompt cache, which main sessions hold for an hour.

## 2026-11-03 — hook-everything (Vumb-VibeCoder/hook-everything, `953e486`)
- **Source:** v5.1, MIT, created that day, 11 commits, 11 stars: 13 copywriting and persuasion
  skills (about 100 KB of SKILL.md) and `tools/slop_scan.py`, a 46 KB stdlib scanner. The "hooks"
  are marketing hooks, not Claude Code hooks. Third repo reviewed from this author, after
  longview-skills and your-token (both rejected).
- **Verdict:** rejected.
- **Reason:** it serves no coding stage, and what it does for copy is already here or would fight
  the house style.
  - Copy is covered: the owner's standard for written English is `better-clear-language`
    (ASD-STE100), and the design-critic agent has a `copy` row. A persuasion pipeline is the
    opposite of what a privacy or standards page is for.
  - Thirteen skills widen triggering ("drafting or auditing copy" would compete with
    `better-clear-language` on every docs turn), the reason other large bundles were rejected.
  - The scanner would flag our own style: rule 15 scores bold-lead bullets as slop, a form
    proposals and this file use on purpose.
  - It is hours old, with no outside users.
- **Idea noted, not proposed:** `--hidden` reports zero-width, bidi, tag-block and lookalike
  characters, a real check for text from outside (pasted posts, fetched pages, a plugin's
  SKILL.md), since tag-block characters can hide instructions from a person. If wanted, a few
  lines of our own stdlib Python, not this file.

## 2026-11-03 — AI Parabellum: "Karpathy CLAUDE.md guidelines" tested (article, 1 Nov)
- **Source:** a test of forrestchang/andrej-karpathy-skills, a single CLAUDE.md of four rules
  (Think Before Coding, Simplicity First, Surgical Changes, Goal-Driven Execution). Its author is
  `forrestchang`, not Karpathy; last commit April 2026, licence unclear.
- **Verdict:** nothing to adopt; no change.
- **Reason:** the two behaviours it changed are ones the stages already require.
  - Test: 4 tasks × 3 runs with the file and 3 without, on a tiny Node project, no other
    instructions. All hidden tests passed both ways; 274 s against 281 s, $2.56 against $2.69.
    With the file, 2 of 3 runs asked before coding on the vague request, and all 3 added a
    regression test on the messy file (none did without). No difference on the clear bug.
  - Asking first is stage 2 (brainstorming); a regression test is stage 4 (TDD, red run quoted);
    "surgical" and "simple" are stage 6 `simplify` and the agents' "do only what the brief asks".
  - Measured against a bare session; ours load a workflow, a project CLAUDE.md and skills, so the
    marginal effect would be smaller. The source is weak: n=3 per setup, a commercial listings
    site with an unnamed byline.
- **Noted:** "state your assumptions and ask when unclear" is the one rule with a measured effect,
  and stage 2 covers it only when a session reaches stage 2. Watch the scorecard's `shrunk`
  share; not worth a rule now.

## 2026-11-03 — Laracraft: Claude code review in GitHub Actions with a subscription (article)
- **Source:** a blog post setting up `anthropics/claude-code-action@v1` on `pull_request`,
  authenticated with a `claude setup-token` OAuth token so reviews count against a Pro or Max
  plan. Opus, `gh pr` tools, high-confidence findings only.
- **Verdict:** not adopted.
- **Reason:** it reviews pull requests, and our work rarely goes through one.
  - The main project integrates by pushing a branch to main: 921 commits in a month, 13 PRs, no
    GitHub Actions. A PR trigger would see a small fraction of the code.
  - Stage 6 already reviews every change before it lands. A CI review after the push would repeat
    it on Opus against the same plan limits (the article says they are shared).
  - One test, with planted bugs: it caught the three it was built to catch, with "detection rates
    on real code not established".
- **Ideas noted, not proposed:**
  - Background subagents in a headless run end with a false "No findings": the author reports the
    official code-review plugin finished green in 4–37 seconds because its subagents were still
    running. If a review ever moves into a scheduled or `claude -p` run, forbid background agents
    and require a turn count before trusting "no findings".
  - A subscription OAuth token as a repo secret is long-lived and tied to one person's plan; the
    article itself says teams should use an API key.
  - The action restores CLAUDE.md from the base branch, so a PR cannot change the rules it is
    reviewed against; a good property if this is ever adopted.

## 2026-11-03 — fatsearch (fatsearch/fatsearch, `b5bfdd3`)
- **Source:** a Rust CLI plus MCP server that "reads the web for agents". MIT or Apache-2.0, 17
  days old, 52 stars; came from a subreddit digest.
- **Verdict:** not adopted. A trial is possible if WebFetch's 403s start to block real work.
- **Reason:** its headline saving is measured against a baseline we don't use.
  - "81× less context" is against tools that dump the page (Firecrawl, Jina, mcp-server-fetch).
    WebFetch already has a small model read the page and return only an answer. Its own agent
    test compares with Firecrawl MCP, not WebFetch, and even there scored 50/51 against 51/51 and
    was slower at the tail (43.8 s against 21.5 s).
  - The real gain is reach: JS rendering and paid unblockers (Oxylabs, Bright Data, Decodo) for
    JS shells, captchas and 403s. Here, over 30 days: about 1,270 WebFetch calls and about 210
    "status code 403" results (rough grep counts). How many blocked a task is unmeasured.
  - It widens the injection surface: WebFetch's summariser stands between raw page text and the
    main model; fatsearch returns raw sections into context. The useful parts need a paid key.
- **Ideas noted, not proposed:** `fats setup` takes the key through a one-time localhost form
  behind a random token, so it never enters the chat, a good pattern for any tool needing a
  secret. A trial would reread the month's 403 URLs through `fats` and count what it reads with no
  paid key.

## 2026-11-03 — r/ClaudeWorkflows: plan review skill + context management (Reddit, `/plan-grind`)
- **Source:** a subreddit digest of a comment with a low score and no replies; the `/plan-grind`
  skill it names is not published.
- **Verdict:** nothing to adopt; no change.
- **Reason:** every step is already here, usually stronger.
  - `/plan-grind` has Claude critique its own plan. Stage 3 dispatches `plan-reality-check`, which
    runs in a fresh context with none of the planner's view and has caught duplicates and
    contradictions a same-context self-review missed.
  - Turning repeated instructions into skills is stage 9 `/retro` and "When a skill is added".
  - `/compact`, a new session per task and handoffs are the session-size rules.
  - Evidence: the author's impression only.

## 2026-11-03 — AI Parabellum: "Matt Pocock's Skills for Claude Code" (article, 31 Oct)
- **Source:** a hands-on test of mattpocock/skills v1.3.2 (27 skills) on Sonnet.
- **Verdict:** nothing to adopt; no change.
- **Reason:** the skills tested duplicate stages we fill, and its numbers argue against adding
  them. One run per task on a toy store, all correct with and without a skill:

  | Task | Plain | With the skill | Cost |
  |---|---|---|---|
  | Bug fix | $0.08, 20s | `/diagnosing-bugs`: $0.12, 28s | 1.5x |
  | Feature | $0.08, 20s | `/tdd`: $0.32, 90s | 4x |
  | Planning | $0.08, 29s | `/grill-me`: $0.23, 83s | about 3x |

  - Only gain: `/grill-me` asked 20 questions instead of 9, and in one run pushed an over-built
    design. n=1, a commercial listings site with no named author.
  - Counterparts here: `/tdd` is `superpowers:test-driven-development` (stage 4),
    `/diagnosing-bugs` is `superpowers:systematic-debugging`, `/grill-me` is
    `superpowers:brainstorming` plus `GRILLING.md`. Installing them adds competing triggers.
  - The numbers support the rule that stages 1–3 shrink for a known fix.
- **Caution noted:** the official plugin ships `improve-codebase-architecture`, and our adapted
  fork lives in `~/.claude/skills`. A second install route duplicates every skill; never install
  the plugin beside the fork.

## 2026-11-03 — unbuilt (vtrifonov/unbuilt, `bf053c9`)
- **Source:** plugin v0.1.0, MIT, 12 days old, 4 stars: a Node 22 validator and three skills
  (extract, build, validate) for publishing software as a spec instead of code.
- **Verdict:** rejected.
- **Reason:** a format for sharing a product without its source, not a development workflow; no
  project here asks that.
  - Extract and build are not among stages 1–9, and the products are shipped, not ideas to give
    away.
  - Its spec shape (requirement IDs with MUST/SHOULD/MAY, Given/When/Then scenarios, milestones
    with "done when") is what `writing-plans` already produces; a second format would compete.
  - It is well built: it treats the instance as untrusted input, never publishes, and keeps an
    opt-in redaction gate. This is not a quality rejection.
- **Ideas noted, not proposed:**
  - "Every MUST has a scenario that cites it", checked by a script: a public-claims parity check
    here already goes further, since it asks the code.
  - Dated evidence with `Expires:` lines: declined twice already (longview-skills, Reddit
    feedback #1). Traps stay true until the code changes.
  - A mechanical leak scan before publishing (emails, IPs, hostnames, home paths, secret shapes,
    masked output). The public copy's re-clean is a hand grep; `scripts/lib/redaction.mjs` (MIT)
    could back a check, but only if a push ever leaks something. None has.

## 2026-11-03 — lean-agents (Lean-LLM/lean-agents, `1baffe5`)
- **Source:** 2 weeks old, 24 commits, 6 stars, no licence: a cross-tool prompt pack (OpenCode,
  Codex, Pi, Command Code, Claude Code).
- **Verdict:** rejected.
- **Reason:** the headline claim is unbacked and the parts we already have.
  - "~66% faster, ~44% fewer tokens" has no benchmark, method or data; its own Limits line says
    no live agent run is implied.
  - The orchestrator rule conflicts with ours: the primary may edit only one-line fixes and must
    delegate the rest to a "CODER" subagent. Stage 4 decides when to dispatch. Forcing every
    multi-file change into fresh contexts is not a demonstrated saving.
  - Part of AGENTS.md is incoherent ("HarnessMM", "certify graph hash … via the request ledger")
    and costs tokens every turn. It denies questions and to-dos outright (OpenCode config),
    removing the owner's checkpoints.
  - No licence, so nothing can be copied. The Claude Code install is two agent files plus
    `@AGENTS.md`, with tool names (`read_file`) that are not Claude Code's.
- **Ideas noted, not proposed:** a "same behaviour, fewer lines?" pass is stage 6 `simplify`;
  "revisit assumptions after three failed fixes" is systematic-debugging. Subagents returning a
  fixed JSON manifest (changes, verify with exact command and exit, blockers) might shrink what a
  dispatch returns; unmeasured, and dispatches here already demand a quoted red run and exit codes.

## 2026-11-02 — software-audit-skill (luigimorel/software-audit-skill, `2b6eaa0`)
- **Source:** frontmatter name `audit-skill`, titled "Vibe App Audit": a read-only security and
  privacy audit for fast-built web and mobile apps. 15.6 KB SKILL.md plus ten references.
- **Verdict:** rejected; no ideas adopted.
- **Reason:**
  - Both security tiers are covered: `security-review` per change (stage 6) and `/security-audit`
    for the whole codebase; Supabase RLS by the `supabase` skills.
  - Its triggers are broad ("review", "harden", "is this safe to ship") and would compete with
    `security-review`.
  - Its README installs to `.agents/software-audit-skill/`, which Claude Code does not load, and
    the frontmatter name does not match the folder.

## 2026-11-02 — thepmcode decision-support (Anmoll-W/thepmcode-skills, `0deee03`)
- **Source:** `skills/decision-support`, 9.5 KB SKILL.md plus eight references (about 70 KB), with
  four modes: EVALUATE (a startup scorecard and kill criterion), GRILL, INVERT, CHALLENGE.
- **Verdict:** rejected; no ideas adopted.
- **Reason:**
  - No demand: owner prompts across all project transcripts hold no request to grill, pre-mortem
    or red-team an idea; every match was pasted or system text.
  - GRILL is `superpowers:brainstorming` plus `GRILLING.md`; INVERT is brainstorming's first
    step; EVALUATE's startup scorecard has no use here.
  - Its description fires on "should we build this" and would compete with stage 2.

## 2026-11-02 — longview-skills (Vumb-VibeCoder/longview-skills, `d1ff7f1`)
- **Source:** 40 skills (about 180 KB of SKILL.md) in core, coding, finance, design and ui, with
  stdlib scanners and a router; each asks "will this hold up in a few years?".
- **Verdict:** rejected; no ideas adopted.
- **Reason:**
  - The coding half duplicates the workflow: diff-review and ai-code-audit are stage 6
    (ai-code-audit's "break the code and see the test fail" is stage 4's red run);
    security-durability is `security-review`; adr-writer is the bundle's `Decision` concepts;
    rollback-path is the `--dry-run` rule; convention and reuse checks are plan-reality-check.
  - Forty skills widen triggering.
  - Its evidence is self-graded: the judge wrote the tasks and rubric, skills were patched after
    seeing the tasks, mostly on Haiku; the author calls it a hint.
  - Assumption tripwires (a check command, expiry and owner) are the only new idea; one-off
    scheduled checks do this here, with no missed tripwire to justify a ledger.

## 2026-11-02 — your-token (Vumb-VibeCoder/Your-token, `39d3533`)
- **Source:** a skill plus a stdlib ledger. Claude estimates each turn's weighted tokens against a
  guessed 5-hour budget and a context meter, and writes `HANDOFF.md` before either runs out.
- **Verdict:** rejected; already covered by measurement.
- **Reason:**
  - This setup measures: OTel telemetry and `claude-cost` record real tokens and cost per
    request; the context nudge fires at 300k and 500k.
  - Its cache claim is wrong here: it says a pause over 5 minutes expires the cache, but the main
    thread's cache held an hour (44 of 45 gaps of 10–60 minutes, 29–31 Oct). cctoken-saverr made
    the same assumption.
  - It skips the weekly limit, the one that bounds a Max account.
  - It calls its script every turn, and `HANDOFF.md` repeats what transcripts keep.

## 2026-11-02 — Overflow (Nitjsefnie/Overflow, `5e3e88e`)
- **Source:** a mutual-credit ledger: spend spare LLM subscription capacity fixing strangers'
  open-source issues, earn points on merge, spend them to get your own issues worked. GitHub
  sign-in; registering a repo grants `admin:repo_hook` or installs its App.
- **Verdict:** rejected; an exchange, not a workflow tool.
- **Reason:**
  - Nothing to put on it: some projects are confidential, and the main project's code, data
    and deploy rules belong in one owner's hands.
  - Earning means running strangers' issue text and "Done when" commands, which its own docs say
    to sandbox without credentials: a separate machine, not this one.
  - Spare capacity is unmeasured: about $509 API-equivalent in four days (29 Oct–2 Nov) with the
    weekly limit in play. The subscription terms for paid-for-points work are unchecked.

## 2026-11-02 — jolitz (superlab-by-supbrt/jolitz, `d08e475`)
- **Source:** a Claude Code project you open to administer servers over SSH, often as root:
  housekeeping, audits, incident triage, fleet updates. A 1,742-line PreToolUse guard blocks
  disk-wiping, boot-loader, SSH-lockout and power-off commands, and fails closed.
- **Verdict:** rejected; one idea adopted.
- **Reason:** nothing to administer: the main project runs on a managed VPS with no root, and the
  provider patches the OS. It also updates itself on every session start (the guard between
  Claude and root would change without review) and needs a passphrase-less SSH key per server.
- **Idea adopted (2 Nov):** its guard is the mechanical form of rules kept only in memory. The
  rule "never empty the production cache" (it holds a replay guard, locks and rate limiters)
  had no hook; a user-level hook now refuses that command when sent over SSH, beside an existing
  one that refuses a dangerous framework flag.

## 2026-11-02 — Sketchy (ddkbs/sketchy, `a480651`)
- **Source:** a layout engine for hand-drawn, interactive diagrams, shipped as a chat skill (4 KB)
  and a desktop MCP extension.
- **Verdict:** rejected.
- **Reason:**
  - No demand: no owner prompt in the dashboard projects' transcripts asks for a diagram; same need
    test as diagram-design.
  - The chat skill loads `sketchy.js` from a CDN branch and follows the current minor version, so
    whatever one maintainer (15 stars) publishes runs beside the scene, which in some
    projects could hold confidential figures.
  - One-off diagrams are covered by the chat's visualize tool and `artifact-diagramming`.

## 2026-11-02 — "context sockets" skill-sharing post (Reddit)
- **Source:** "Sharing Claude skills across clients without forking them". Skills hold generic
  guidance; a *context socket* names a document in the client's knowledge base instead of stating
  client facts; a *process socket* names how the business does a step, with a default line.
- **Verdict:** no change; the pattern is already how the workflow is built.
- **Reason:** process sockets with defaults are the stages, with each project's `## Workflow`
  section supplying substitutions (`check-names.py` checks every project fills them in); context
  sockets are the knowledge bundles and CLAUDE.md. Shared socket names across authors do not
  apply to one owner.
- **The fork problem it describes is real here, once:** improve-codebase-architecture is "heavily
  adapted" from mattpocock/skills@4ae2317. If upstream changes, the post's fix is right: restore
  upstream's SKILL.md and move local adaptations into a file it points to.
- **Found while checking:** better-clear-language had no provenance comment, which would have left
  it untracked by the monthly upstream check; fixed.

## 2026-11-02 — AlanChen4/skills (`798fe2d`)
- **Source:** better-clear-language, better-codex-superfan, better-one-by-one, better-walkthrough.
- **Verdict:** partly adopted. better-clear-language is adopted for text colleagues read in
  dashboards (2 Nov, after a trial); the other three are rejected.
- **Reason:**
  - **better-clear-language** (2.9 KB plus an 84-line `check_text.py`, no network): a plain-English
    (ASD-STE100-style) pass with a ban list of filler, em dashes and rhythmic triples that keeps
    required terms and exact names. Dashboard tooltips and how-to text are read by colleagues, and
    no project had a writing rule. No recorded complaint, so it began as a trial.
  - **Trial:** six of 76 labelled tooltips in one dashboard were rewritten in a scratch file. The
    checker found 5 em dashes and one "actually" in the originals and passed the rewrite.
    Sentences went from 20.6 to 13.6 words, the text from 413 to 434 words (+5%), every number
    kept. The first pass dropped one fact and turned "not all virgin" into "many"; comparing
    against the original caught both, which is why the project line requires a fact check. The
    owner judged it better and adopted it.
  - **better-walkthrough:** interactive D2 diagrams of code; needs `d2`, Node and `npm ci`, and
    explains code to developers where the audience reads a dashboard. Same need test as
    diagram-design.
  - **better-one-by-one** (497 bytes): numbers items `(i/N)`; the app's task list shows progress.
  - **better-codex-superfan:** Codex only; `loop` and `schedule` cover recurring work.

## 2026-11-02 — master-console (cygaco/master-console v2.1.0, `ee72825`)
- **Source:** an "AI operating system" installed into a project's `.claude/`: a persona over
  Product, Engineering and Growth departments, builders in worktrees, a review gauntlet, a sprint
  lifecycle and a sleep/dream memory cycle. 235 slash commands, 78 hooks, 1,701 files, about 13 MB.
- **Verdict:** rejected. Same reasons as claude-vibe-squad.
- **Reason:**
  - It replaces the workflow (stages, plan-reality-check, review agents, knowledge bundles).
  - Hook load: 39 PreToolUse and 24 PostToolUse hooks, a Node process per hook on nearly every
    call, overhead unmeasured.
  - It writes into the project: copies its manifest into `.claude/`, compiles `settings.json` and
    merges into CLAUDE.md, which a test caps at 400 lines in the main project.
  - Cross-lab review needs Codex and Antigravity CLIs; Windows-first (PowerShell installer),
    unverified on macOS; AGPL-3.0.
- **Idea noted, not proposed:** "every policy names an enforcer or logs the gap", which the main
  project mostly does already (smoke tests, parity checks, a hook per costly rule).

## 2026-11-02 — claude-vibe-squad (mtarcure/claude-vibe-squad v2.0.0, `5392a48`)
- **Source:** a second orchestrator: a coordinator in a tmux control room dispatching Markdown
  task files to 71 specialists, each bound to Codex, Claude, Gemini or Grok in its own worktree,
  with cross-family review and an Obsidian memory. 1,551 files, about 14 MB.
- **Verdict:** rejected.
- **Reason:**
  - It replaces what stages 3–5 and the knowledge bundles do, so it would run beside them.
  - Four model families, one in use: cross-family review, its main quality claim, needs
    authenticated Codex, Gemini and Grok CLIs.
  - Its own security note is disqualifying: optional launchd agents run checkout code on every
    launch with the user's shell secrets, and one owns the authenticated browser; workers run with
    full user permissions.
  - Much of the skill set is smart-contract and bug-bounty auditing and game and audio design.
- **Ideas noted, not proposed:** check a branch's changed paths against the plan's Create/Modify
  list at integration (plan-reality-check checks the list, but nothing checks the diff against
  it). Its installer keeps hooks out of tracked files, so checking out another branch cannot change
  the code git runs; a tracked `core.hooksPath` is low risk while every branch is the owner's.

## 2026-11-02 — Comet (Shoot2Skoot/comet-in-claude, `astronaut-buddy` 0.1.0)
- **Source:** a desktop-app mod (about 1,400 lines of TypeScript): an animated astronaut above the
  prompt box with readouts for free context, weekly usage left, task progress and the git branch.
- **Verdict:** rejected as a workflow change; the owner may install it for fun.
- **Reason:**
  - Harmless from the source read: no network calls, no context-injecting hooks, no tokens. Its
    one side effect is `git status --porcelain=v1 --branch` at session start, after each turn and
    after every file-changing tool.
  - It adds little: context and spend are covered by the nudge and `claude-cost`; the weekly-limit
    readout is the only one not on screen elsewhere.
  - `git status` takes `index.lock`, so in a shared checkout a concurrent `git commit` can hit
    "index.lock exists" (unmeasured; `GIT_OPTIONAL_LOCKS=0` would avoid it, the plugin does not set
    it).
  - A day old, no licence; if installed, leave marketplace auto-update off.

## 2026-11-02 — open-design-agent-kit design systems (feimacode/open-design-agent-kit)
- **Source:** the kit's `claude-design-systems/`, importable into Claude's design systems.
- **Verdict:** rejected.
- **Reason:**
  - The main project already has a design system (a read-only base stylesheet plus its own), and
    UI work is judged against that. Same conclusion as taste-skill, hallmark and impeccable.
  - Most entries are brand clones (airbnb, stripe, apple, spotify, tesla, uber…); a page in
    another brand's look is impersonation, which the Artifact tool refuses to publish.
  - The generic styles add nothing a throwaway mockup needs. The kit claims 270+ skills and a
    plugin; only the design systems were reviewed.

## 2026-11-02 — cogit (erensrtky/cogit v0.31.0, `072eacc`)
- **Source:** a Claude Code plugin plus an npm CLI. It records each user message as a "thought
  commit" in `.cogit/`, links code commits with a `Thought:` trailer, and uses a headless
  `claude -p` on Haiku every 5 turns and at session end.
- **Verdict:** rejected for now.
- **Reason:**
  - Cost is not the problem: the guide puts it near a cent a session (the author's claim,
    unmeasured here).
  - Its git hooks fight the commit rules: `init` edits `prepare-commit-msg` and `pre-commit` and
    follows `core.hooksPath`, so in a project that tracks its hooks it edits tracked files, and the
    `pre-commit` block stages the record with every code commit, which breaks committing by path
    in shared checkouts.
  - Worktrees: under the commit policy each worktree keeps its own record; under the ignore policy
    sessions write the main checkout's gitignored `.cogit/`, changing no tracked file but putting
    concurrent writes in one folder (it keeps locks; unmeasured). Corrected 2 Nov; the first
    version said it wrote into the shared checkout.
  - It adds hooks to every turn (`UserPromptSubmit`, `Stop`, and `PreToolUse` on every Edit/Write,
    which injects "what was tried here" into the main thread, 82% of spend). It is committed and
    pushed by default, the headless sign-in has expired, and it reached v0.31 in six days.
  - The need is mostly covered by `Decision` concepts, verdict logs, red-run quotes and transcripts.
- **Worth revisiting:** the commit-to-reason link (`cogit why <sha>`) and rejected options shown
  before editing are the new ideas. Re-review past 1.0, trialled under the ignore policy in a
  project with no shared checkout.

## 2026-11-01 — [diagram-design](https://github.com/cathrynlavery/diagram-design) (v2.6.136)
- **Source:** MIT: a skill that writes each of 45 diagram types as one self-contained HTML + SVG
  file in an editorial house style, with optional Python scripts for checks, export and import.
- **Verdict:** rejected; no ideas adopted.
- **Reason:**
  - No need: in 233 transcripts across 31 projects, the only owner prompt mentioning diagrams,
    flowcharts or Mermaid is this review request.
  - Claude's own artifact-diagramming and visualize skills already cover the occasional diagram.
  - Its SKILL.md is 30,874 bytes, against the 20k compaction guard (see superpowers below), and
    the skill is 5.7 MB with 60 references.
  - Brand onboarding blocks the first diagram.
- **Would change it:** regular diagram requests from the owner; try the built-in skills first
  even then.

## 2026-11-01 — [graphify](https://github.com/Graphify-Labs/graphify) (v1.0.0)
- **Source:** Apache-2.0, PyPI `graphifyy`: a tree-sitter knowledge graph of the repo, queried via
  `graphify query|path|explain` in place of grep and Read.
- **Verdict:** rejected for now; no ideas adopted.
- **Reason:**
  - Install adds PreToolUse hooks on Bash|Grep and Read|Glob (every call; `--strict` denies the
    first raw read). That's a settings edit.
  - It adds a CLAUDE.md "query the graph before any grep or read" rule, which competes with a
    knowledge-docs-first rule and the CLAUDE.md size budget.
  - Its skill.md is 48,455 bytes, against the 20k compaction guard.
  - Its git hooks rebuild graph.json on every commit.
  - Its code evidence is n=6 on ERPNext: 70.8% to 82.0% coverage at about 140K tokens per query,
    with no token saving reported. The "80%" claim is for the paid Cloud.
  - String- and container-resolved wiring in PHP frameworks is where a static graph is weakest.
    That was unmeasured until the trial below.
- **Trial (owner-approved):** hook-free, code-only, on the main Laravel project, five questions.

  | | graph first | grep/read |
  |---|---|---|
  | Context tokens | 1.68M | 0.83M |
  | Time | 2x | 1x |
  | Questions answered correctly | 4 of 5 | 5 of 5 |

  Graph-first lost the 5 same-namespace users of one class (the graph has no edge, because PHP
  needs no `use` for the same namespace). `query` returned unrelated Swift nodes; only
  `explain <Class>` was accurate, and grep matched it.
- **Would change it:** a release whose PHP resolver links same-namespace references, re-run on
  the same five questions.

## 2026-11-01 — [superpowers](https://github.com/obra/superpowers) (v7.0.1, against installed 7.0.0)
- **Verdict:** kept (it is the base of stages 2–7); the 20,000-character compaction limit adopted
  as a size guard on owned skills.
- **Reason:** after a compaction Claude Code re-attaches each invoked skill cut at 20,000
  characters ([obra/superpowers#2481](https://github.com/obra/superpowers/issues/2481): one
  session lost subagent-driven-development's five-round limit and ran 18 fix rounds). 7.0.1
  splits the three 7.0.0 skills over the limit (subagent-driven-development 32,577 bytes,
  writing-skills 26,623, executing-plans 20,405; the first and third are stage 4, which runs in
  the long sessions that compact). The brainstorming retune (reads the project first, two or
  three approaches, a short design doc even for a small change) fits stage 2's approval gate.
  The official marketplace still pinned 7.0.0, so the owner installed 7.0.1 from the author's
  own marketplace and disabled the old copy; switching back is an option once the official one
  catches up. Adopted: `check-names.py` fails on an owned `SKILL.md` of 20,000 bytes or more,
  and an owned skill of 22,223 bytes was split to 15,573.

## 2026-11-01 — [checkmate](https://github.com/rover-001/checkmate) (v2.1.0, re-review)
- **Source:** MIT. First reviewed at v1.1.0 on 25 Oct, before this file existed; the owner filed
  [rover-001/checkmate#1](https://github.com/rover-001/checkmate/issues/1) with five
  suggestions, and the author fixed each in v1.2.0–v1.2.2 and closed it.
- **Verdict:** rejected for now: the code issues are fixed; the gain for this setup is unmeasured.
- **Reason:** it injects about 1.8 KB of "goal-driven" rules at SessionStart (shortest path, terse
  answers, decide, ask rarely, finish, verify with evidence, earn complexity, a closing status
  line), with lite/full/ultra modes and a `/checkmate-gain` report. Every point in issue #1
  checks out in the v2.1.0 source. But every published result compares it with a bare agent (271
  vs 585 median output tokens; 97.2% vs 86.8% pass); its `realistic-*` arms (a CLAUDE.md plus a
  concise style, i.e. this setup) are in `benchmarks/run.mjs` but unpublished. Output tokens are
  14.9% of spend here ($50.78 of $341.66, 29 Oct–1 Nov), so even halving them saves at most ~7%,
  part of which a concise style already takes; the big costs (context over 400k, idle cache
  rebuilds) it does not touch. It overlaps the concise style, the CLAUDE.md verification rules
  and `verification-before-completion`; its "never assert on text" pulls against a
  markup-asserting test suite.
- **Would change it:** a published realistic-arm gain over a concise style plus CLAUDE.md, or a
  one-week trial on one project compared via `/checkmate-gain --sessions` and the month's
  scorecard; the owner's call.

## 2026-11-01 — [taste-skill](https://github.com/Leonxlnx/taste-skill) (v2)
- **Source:** MIT: an anti-slop art-direction skill of the same kind as impeccable and Hallmark
  (both rejected). `draw.mjs` deals three of twenty "researched directions" from about 1.8 MB of
  JSON; `inspect.mjs` (Node 22+, Chrome) enforces a "dated tells" registry; a screenshot
  look-and-fix loop closes the run.
- **Verdict:** rejected; no ideas adopted.
- **Reason:** its banned list is the main project's house style: hairline rules and 1px boxes,
  tracked uppercase captions, mono labels, soft card shadows. The project's stylesheets use all
  of them (85 `1px solid`, 29 `letter-spacing`, 13 uppercase labels, 16 `box-shadow`), so its
  inspector would fail the design system. It sets the design ("adopt the dealt direction";
  `--keep palette,type` still deals the composition), where the project's look comes from its own
  stylesheets. Its description fires on nearly all UI work, competing with `frontend-design` and
  the design-critic agent. It needs Node 22+ and Chrome and fetches images over the network, in a
  project with no JS toolchain by rule. Screenshot-and-fix is covered by stage 5 and the critic.

## 2026-11-01 — [Hallmark](https://github.com/Nutlope/hallmark) (v2.0.0)
- **Source:** Together AI, MIT: a design skill that builds new pages from one of fifty themes, hero
  first, then runs `sloplint` (static linter plus a puppeteer-core/Chrome render tier) and a
  fresh-context reviewer. Lists impeccable (rejected below) as an inspiration.
- **Verdict:** rejected; no ideas adopted.
- **Reason:** wrong job: the project is an existing app with a read-only base stylesheet, and
  Hallmark's own SKILL.md says not to run it on an existing design unless named; its themes,
  `tokens.css` and new fonts are the opposite of that styling. Its "Floor" checks, run against the
  project, found nothing (no `transition: all`, `overflow-x: hidden`, animated geometry or
  `@keyframes`; 27 `:focus-visible` rules); its only hits, 13 uppercase labels, are house style
  that one Floor rule would misflag. It needs npm, puppeteer-core and Chrome where the project has
  no JS toolchain by rule; headless screenshots and the design critic already give the browser
  check and the fresh reviewer. Its description would fire on every new screen, competing with
  `frontend-design`.

## 2026-11-01 — [agent-sleep](https://github.com/mocodainteractive-pixel/agent-sleep)
- **Source:** MIT, created 29 Oct 2026: a SessionEnd hook turns each transcript into memory files
  via background `claude -p`; a daily script checks each memory's `source:` and runs its
  `verify:` command; entries expire after `ttl_days` (default 30).
- **Verdict:** rejected; no ideas adopted.
- **Reason:** its source check, run over 39 real memories, found 0 stale (10 "missing" were all
  false alarms: paths relative to another repo, partial paths, URL fragments, a file on the remote
  branch but not the lagging checkout); verifying a named file at the moment of use already covers
  it. TTL expiry is wrong for traps and decisions, which stay true until the code changes. The
  hook would start an unsupervised background Opus run with Bash, Write and Edit for each of ~38
  sessions in 3 days, and needs a `settings.json` edit. Running each memory's `verify:` with
  `bash -c` daily turns a planted memory into a daily command.

## 2026-11-01 — [T3 Code](https://github.com/pingdotgg/t3code) (v0.1.6)
- **Source:** found via an [install review](https://aiparabellum.com/t3-code-claude-code-install-review/).
- **Verdict:** rejected; no ideas adopted.
- **Reason:** a visual front end over an agent already here (threads, approvals, diff panel,
  remote pairing). Claude Code's own desktop Code tab gives all of that plus what this workflow
  depends on and T3 Code lacks: cross-session messaging, side sessions and worktrees, the task
  list and wrap-up, Remote Control. Against it: new threads default to Full access, skipping the
  auto-mode classifier that sent settings and scheduled-task edits to the owner; telemetry on by
  default; the Agent SDK route may burn the 5-hour limit faster (unmeasured); v0.1.6, "very
  early" by its own README; its "no data to T3" claim is the maker's own, unaudited.

## 2026-11-01 — Reddit feedback #2 (review-loop hardening)
- **Verdict:** adopted.
- **Reason:** hand-offs between sessions were chat messages, leaving nothing on disk to read or
  veto; rejections lived only in one session's history; a change was checked for landing, not for
  meeting its goal. Now: proposal files, this file, and a fresh-subagent check of each diff.

## 2026-11-01 — Reddit feedback #1 (rules pile up until they contradict)
- **Verdict:** adopted.
- **Reason:** there was no record of why each rule existed and nothing that removed one. Now: a
  changelog, a line and word budget, and a monthly deletion pass. The suggestion to remove a rule
  and see whether results get worse is not adopted yet: it needs a quality measure (above).

## 2026-11-01 — [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy)
- **Verdict:** partly adopted.
- **Reason:** its skill did not fit: it needs Node and Chrome where the main project has no JS
  toolchain, its pages are about 1 MB, and its visual style clashes with the project's existing
  design system. Adopted: size a task before starting, and 2x close-up crops of a changed region
  for the design-critic agent. Its staleness and exit-code checks were already covered here.

## 2026-11-01 — [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill)
- **Verdict:** adopted, owner-typed only.
- **Reason:** a whole-codebase audit that per-change `/security-review` does not give. Set to
  `disable-model-invocation` and never scheduled, because a standard run is many agents.

## 2026-11-01 — improve-codebase-architecture, from [mattpocock/skills](https://github.com/mattpocock/skills)
- **Verdict:** adopted (monthly, owner-typed; a scheduled task runs its scan-and-report half).
- **Reason:** finds deepening opportunities that per-feature review does not; adapted to read a
  project knowledge bundle.

## 2026-11-01 — [pbakaus/impeccable](https://github.com/pbakaus/impeccable)
- **Verdict:** not adopted after a trial run.
- **Reason:** v4.8.0, telemetry off, against four pages of a local server. Its detector found
  nothing the existing design review had not, and its main warning flagged a background colour
  the owner had deliberately chosen. Its one real lead (policy pages running about 100 characters
  a line) was kept as a note.

## 2026-10 — two token-saving / optimizer plugins
- **Verdict:** not adopted.
- **Reason:** measured against the local usage log first: one assumed a 5-minute prompt cache
  where main sessions held one hour, the other's guards had zero hits. Reviewing them produced
  the session-size habits in `dev-workflow.md` instead.
