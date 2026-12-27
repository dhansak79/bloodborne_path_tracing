# Refactoring backlog

## First measurements

The [complete baseline dashboard](BASELINE.md) records the first complete snapshot at
`2395d6be9cf0532474f5f47133bede238306b7ee`. The [ranked queue](codehealth-queue.csv) includes
every one of the 470 maintained and 155 upstream files with a numeric score below 10.0,
ordered by severity band, subsequent change count, exact score and path. The
[full inventory](codehealth-baseline.json) also accounts for unsupported and no-scorable-code
paths, dependencies, generated outputs, and non-code data.

The first four scores below were measured from the clean snapshot
`8e408650537bda3a51a8099e422b080891dcee7b` on 2026-12-27 using CodeScene MCP 1.5.1. All
four match the complete CLI 1.0.41 baseline exactly. Preserve the precise returned scores.

| ID | Path | Score | Evidence and next action | Track / state |
| --- | --- | ---: | --- | --- |
| CH-001 | [`scripts/game_dir.py`](../../scripts/game_dir.py) | 9.53 | `find_game_dir` has 2 bumps and cyclomatic complexity 9. Establish a small pilot using E/G while preserving explicit path precedence and error behavior. | A / ready |
| CH-002 | [`run.py`](../../run.py) | 3.52 | `main` has complexity 123, 21 bumps and nesting depth 4. Identify cohesive startup phases and existing `test_run_*.py` coverage before extraction; preserve the packaged runner and restart behavior. | B / needs task plan |
| CH-003 | [`gpu/shim/bbport_settings.h`](../../gpu/shim/bbport_settings.h) | 9.68 | Run detailed review, identify callers and check shared settings ABI and defaults. | B / needs review |
| CH-004 | [`rt_bounce.cpp`](../../gpu/shadps4/video_core/renderer_vulkan/rt_bounce.cpp) | 1.001246083351542 | `RtBounce::Record` is a Brain Method with 97 bumps and nesting depth 9. `ApplyFog` has 19 bumps and depth 6. Catalogue responsibilities/command-flow invariants, establish GPU evidence, and start with bounded host-side logic and safe file splits. | C / needs task plan and evidence |
| CH-005 | [`rt_bounce.comp`](../../gpu/shadps4/video_core/host_shaders/rt_bounce.comp) | Unsupported | CodeScene MCP explicitly reported `.comp` as an unsupported file type. Map shader stages, host interfaces and fixed-input or matched-frame tests before refactoring large shader routines. | C / unsupported-language track |
| CH-006 | [`vk_rasterizer.cpp`](../../gpu/shadps4/video_core/renderer_vulkan/vk_rasterizer.cpp) | 1.000055005993485 | Top-ranked measured hotspot, with Brain Method, nesting and other complexity findings. Identify independent recording/geometry responsibilities and establish verification before splitting. | C / needs task plan and evidence |
| CH-007 | [`bbport_launcher_win.py`](../../launcher/bbport_launcher_win.py) | 1.43 | Third-ranked measured hotspot, with module size, nesting, complexity and argument-count findings. Identify pure settings/layout/launch responsibilities and validate the existing launcher suite baseline. | A/B / needs task plan |
| CH-008 | [`bbport_overlay.cpp`](../../gpu/shim/bbport_overlay.cpp) | 1.45 | Fourth-ranked measured hotspot. Identify settings-panel responsibilities with existing dev/public and shared graphics tests. | B/C / needs task plan |

CH-001 baseline verification returned **5 tests passed** in `python3 -m unittest discover -s tests -p 'test_game_dir.py'`
on macOS. No source refactors have been applied yet.

Choose CH-001 to calibrate the workflow before scaling. In parallel with inventory and oracle
work, CH-002 is a candidate for the first severe-debt wave. CH-004 is central to this project
and remains a high priority. Break it down into independently verifiable responsibility groups
instead of treating its nearly four thousand-line `Record` method as a single rewrite.

40 maintained files are in the Red band, 262 in Yellow, 168 in Green, and 360 are optimal.
Start preparing the red-band tasks after the small CH-001 pilot, prioritising the highest-risk
renderer work alongside development of the GPU verification harness. Use the queue to select
additional tasks and refresh the detailed review when beginning each one. The baseline also
records 206 maintained files with an explicit null score and 75 unsupported code/build paths;
review their maintainability dispositions as part of the whole-codebase campaign.

## Infrastructure backlog

| ID | Deliverable | Exit evidence |
| --- | --- | --- |
| CH-I01 | Full scope inventory and sweep — done | [Baseline](codehealth-baseline.json) and [dashboard](BASELINE.md) record 2,333 tracked paths, all 1,502 eligible files analysed, zero unresolved results, and a complete ranked debt queue |
| CH-I02 | Reference test and build matrix | Verified relevant test commands, baseline failures/skips, dev/public configurations and a Windows execution path |
| CH-I03 | Mechanical refactoring guards | Tested constant/call/structural comparisons with combined checks for file moves and known limitations |
| CH-I04 | Frame, command/resource and performance comparison | Matched reference/candidate runs, repeat variance, documented scenario corpus, captured artifacts and pass/fail criteria |
| CH-I05 | Campaign reporting and safeguards — in progress | Versioned CodeScene and CodeRabbit hooks merged; [current snapshot](codehealth-current.json) and ranked queue initialized. Continue refreshing the sweep and checking integrated wave changes. |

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
| 2026-12-27 | CH-I01 | Complete baseline at `2395d6b`. 830 maintained files scored, mean 8.660, 360 optimal (43.4%), 40 red. 276 upstream files scored; 396 total explicit no-scorable-code results; zero analysis errors. All three sweep/report tools scored 10.0. CH-001 remains the first refactoring pilot. |
