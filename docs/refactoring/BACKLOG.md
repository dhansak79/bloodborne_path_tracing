# Refactoring backlog

## First measurements

This is a seed backlog. Measure the complete inventory before ranking the entire repository.
The sample was measured from the clean snapshot `8e408650537bda3a51a8099e422b080891dcee7b`
on 2026-12-27 using CodeScene MCP 1.5.1. Local `cs version` reported 1.0.41. The CLI and MCP
scores have yet to be calibrated against one another. Preserve the precise returned scores.

| ID | Path | Score | Evidence and next action | Track / state |
| --- | --- | ---: | --- | --- |
| CH-001 | [`scripts/game_dir.py`](../../scripts/game_dir.py) | 9.53 | `find_game_dir` has 2 bumps and cyclomatic complexity 9. Establish a small pilot using E/G while preserving explicit path precedence and error behavior. | A / ready |
| CH-002 | [`run.py`](../../run.py) | 3.52 | `main` has complexity 123, 21 bumps and nesting depth 4. Identify cohesive startup phases and existing `test_run_*.py` coverage before extraction; preserve the packaged runner and restart behavior. | B / needs task plan |
| CH-003 | [`gpu/shim/bbport_settings.h`](../../gpu/shim/bbport_settings.h) | 9.68 | Run detailed review, identify callers and check shared settings ABI and defaults. | B / needs review |
| CH-004 | [`rt_bounce.cpp`](../../gpu/shadps4/video_core/renderer_vulkan/rt_bounce.cpp) | 1.001246083351542 | `RtBounce::Record` is a Brain Method with 97 bumps and nesting depth 9. `ApplyFog` has 19 bumps and depth 6. Catalogue responsibilities/command-flow invariants, establish GPU evidence, and start with bounded host-side logic and safe file splits. | C / needs task plan and evidence |
| CH-005 | [`rt_bounce.comp`](../../gpu/shadps4/video_core/host_shaders/rt_bounce.comp) | Unsupported | CodeScene MCP explicitly reported `.comp` as an unsupported file type. Map shader stages, host interfaces and fixed-input or matched-frame tests before refactoring large shader routines. | C / unsupported-language track |

CH-001 baseline verification returned **5 tests passed** in `python3 -m unittest discover -s tests -p 'test_game_dir.py'`
on macOS. No source refactors have been applied yet.

Choose CH-001 to calibrate the workflow before scaling. In parallel with inventory and oracle
work, CH-002 is a candidate for the first severe-debt wave. CH-004 is central to this project
and remains a high priority. Break it down into independently verifiable responsibility groups
instead of treating its nearly four thousand-line `Record` method as a single rewrite.

Other likely areas for the full sweep (unmeasured here) include the Windows launcher,
`bbport_overlay.cpp`, `vk_rasterizer.cpp`, `rt_geometry_cache.cpp`, `rt_accel.cpp`,
`vk_temporal_upscaler.cpp`, the shader recompiler, local runtime and networking adapters,
translation and settings modules, and tests. Rank those areas from measured findings.

## Infrastructure backlog

| ID | Deliverable | Exit evidence |
| --- | --- | --- |
| CH-I01 | Full scope inventory and sweep | Reproducible machine-readable baseline at a recorded commit, complete eligible/unsupported/upstream/generated/non-code classification, explicit errors and coverage report |
| CH-I02 | Reference test and build matrix | Verified relevant test commands, baseline failures/skips, dev/public configurations and a Windows execution path |
| CH-I03 | Mechanical refactoring guards | Tested constant/call/structural comparisons with combined checks for file moves and known limitations |
| CH-I04 | Frame, command/resource and performance comparison | Matched reference/candidate runs, repeat variance, documented scenario corpus, captured artifacts and pass/fail criteria |
| CH-I05 | Campaign reporting and safeguards | Current sweep refreshed per wave, full change-set review, per-file 10.0 progress, regression detection on normal changes |

## Task lifecycle

Use `ready`, `in progress`, `partial`, `verification pending`, `blocked` or `done`. A file at a
safe plateau below 10.0 is `partial` or `blocked` with a reason. Update the row after changes
land. When a file splits, track the related destination files against the same original task
until every scorable output has reached 10.0. Larger tasks can link to a separate report in
this directory when their evidence or history outgrows the table.

## Task template

```markdown
### CH-<id> — <file or responsibility>
- Status / owner (if assigned):
- Base revision / affected paths and callers:
- Ownership / support classification / risk track:
- Exact initial scores and detailed smell findings:
- Target: 10.0 for all affected scorable files
- Proposed recipes in small steps:
- Invariants and relevant configurations:
- Baseline verification commands, environment and results:

| Step | Recipe / target | Before → after | Review change | Verification / evidence | Decision |
| --- | --- | --- | --- | --- | --- | --- |

- Candidate revision and final review:
- Final scores for every affected and new file:
- Outstanding smells, rejected experiments, and next safe step:
- Playbook changes or recipe candidates (link evidence):
```

## Progress ledger

| Date | Task | Result |
| --- | --- | --- |
| 2026-12-27 | Campaign setup | Measured four scorable files, identified unsupported compute shader, verified game-directory test baseline; full inventory and first refactoring step pending. |
