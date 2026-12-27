# Code Health 10.0 campaign

## Mission

Bring the entire Bloodborne Path Tracing codebase to the highest achievable maintainability
standard, with **CodeScene Code Health 10.0 for every maintained, scorable file** as the primary
success criterion. Make it easier for people and agents to work on the port, renderer and
tooling without introducing gameplay, image quality, performance or compatibility regressions.

The campaign draws on Daniel and Markus Borg's [3sx refactoring campaign](https://github.com/codescene-research/3sx/blob/8f26d682b0da1dfa4ade6320e8117a1b58cc6783/docs/refactoring/README.md),
specifically the file-level baseline, incremental transformations, closed recipe catalogue,
mechanical guards, detailed reviews when the score stalls, and a playbook that grows from
experiments. 3sx's [replay comparison](https://github.com/codescene-research/3sx/blob/8f26d682b0da1dfa4ade6320e8117a1b58cc6783/docs/refactoring/REPLAY-VERIFICATION.md)
also provides a model for comparing two builds against identical inputs. Our equivalents will
include configuration fixtures, guest state, GPU command and resource traces, shader tests,
matched frame captures and repeatable performance runs.

## 1. Define the whole-codebase target

The inventory starts with every tracked file. Include inherited port code we maintain,
headers, tests, Python tooling and release automation with the same ambition as the PT
renderer. In particular, `gpu/shadps4/` contains both imported code and substantial local
renderer work. It must be inventoried at file level. A directory name alone is insufficient
evidence of ownership.

| Area | Scope and treatment |
| --- | --- |
| `src/`, `gpu/shim/`, `gpu/shadps4/` | Runtime, guest ABI, Vulkan renderer, shader recompiler, local modifications and maintained inherited code |
| `gpu/bbnet/`, `gpu/dlss_bridge/`, `gpu/fsr24/`, `gpu/fsr411_dx12/`, `gpu/fg401_dx12/` | Local integration code and maintained modifications, including provider interfaces |
| `launcher/`, `run.py`, `scripts/`, `tools/`, `packaging/` | Launch, settings, preparation, translation, save handling, diagnostics, distribution and development tooling |
| `tests/` | Maintained test sources, fixtures and helpers, with the same Code Health goal for scorable code |
| GLSL, HLSL, shell scripts, build files and data | Track support per language, and verify maintainability and correctness with the language-specific checks in [VERIFICATION.md](VERIFICATION.md) |
| `gpu/third_party/`, `third_party/`, `gpu/bbnet/vendor/`, graphics SDK and other imported/generated sources | Review provenance and local changes individually, record responsibility and upstream revision, and plan upstream improvements, upgrades or local refactoring as appropriate |

The default scope includes every maintained file that CodeScene can score. At baseline time,
classify every tracked path as scorable maintained code, maintained code without a score,
upstream-controlled dependency, generated output or non-code asset/data. Record explicit
reasons and dispositions for upstream-controlled and generated files, including local patches.
See [dependency pins](../DEPENDENCIES.md), [vendor provenance](../../gpu/VENDOR.txt) and
[third-party terms](../../THIRD_PARTY.md). Report the number and health of any scorable vendor
files separately where useful. Their remaining debt and disposition stay visible for the owner
to decide whether to pursue upstream or take on maintenance locally. Changing the scope
requires a documented decision and corresponding restatement of the baseline.

Use the exact numeric score returned by the analyzer. The project-wide mean and band counts
are indicators of progress. Completion requires every in-scope scorable file to equal 10.0,
including files introduced by splitting a module. Files with unknown scores, analysis errors
or outstanding verification remain open. Unsupported code has its own maintainability backlog
and evidence. CodeScene cannot certify a numerical 10.0 for those languages.

## 2. Establish the baseline and measure progress

The initial complete baseline was measured on 2026-12-27 at commit
`2395d6be9cf0532474f5f47133bede238306b7ee`, containing 2,333 tracked files. The
[baseline dashboard](BASELINE.md), [immutable snapshot](codehealth-baseline.json),
[current snapshot](codehealth-current.json) and [ranked debt queue](codehealth-queue.csv)
are the campaign's starting point. All 1,502 eligible source paths were analysed by
CodeScene CLI 1.0.41 with four concurrent workers and default rules. Of those, 1,106
received numeric scores and 396 returned an explicit no-scorable-code result. No analysis
errors remain. The four early MCP scores in [BACKLOG.md](BACKLOG.md) match this CLI sweep.

The maintained-code baseline is 8.660 mean Code Health with 360 of 830 scored files at
10.0 (43.4%). The 470 remaining scored files and the unscored-code inventory define the
maintained campaign backlog. Upstream dependency debt covers another 155 scored files.

The [sweep tool](../../tools/codehealth_sweep.py), inspired by
[3sx's sweep script](https://github.com/codescene-research/3sx/blob/8f26d682b0da1dfa4ade6320e8117a1b58cc6783/tools/codehealth_sweep.py),
analyzes committed blob contents with bounded concurrency and checkpoints every 25 results.
The [inventory policy](../../tools/codehealth_inventory.py) records scope by path, including
37 locally modified imported files identified from the shadNet patch and annotations and
AMD's original/current source checksum manifests. It also includes the inherited FSR-Vulkan
integration outside the upstream SDK, and the entire maintained shadPS4 renderer/recompiler.
The first sweep classifies 403 generated FSR artifacts, 229 non-code paths, and 590
upstream-source paths separately. No dependency is silently dropped from the inventory.

For subsequent waves, run from the repository root on the desired committed revision.

```sh
python3 tools/codehealth_sweep.py --revision HEAD --output out/codehealth/next.json --workers 4
```

Use `--resume` with the same arguments after a timeout or interrupted sweep. The tool verifies
the revision, analyzer, rules and scope fingerprint, retries pending/error rows, and preserves
completed snapshots. Use a fresh output name per revision. When the sweep reports zero unresolved
paths, promote it to `codehealth-current.json` and regenerate the current dashboard and queue.

```sh
cp out/codehealth/next.json docs/refactoring/codehealth-current.json
python3 tools/codehealth_report.py docs/refactoring/codehealth-current.json \
    --markdown docs/refactoring/CURRENT.md --queue docs/refactoring/codehealth-queue.csv
```

The historical baseline remains at its original revision. The three reporting tools were
added after that revision and individually reviewed at Code Health 10.0; they will be included
in the first subsequent committed-tree sweep. The baseline records the equivalent inventory
fingerprints used during the first measurement. The scope rules are checked in with the tools.

### Measurement protocol

1. Enumerate tracked files with `git ls-files`, plus new source paths when assessing a patch.
   Classify them using the inventory above and confirm analyzer support. Keep the ruleset,
   analyzer version, scope policy, date and exact Git revision with every sweep.
2. Use `code_health_score` and `code_health_review` from CodeScene MCP or the installed
   `cs review <file> --output-format json`. Validate the CLI's results against MCP on a
   few files before mixing measurements. Start with small batches, preserve partial results,
   retry failed paths with reduced concurrency, and keep explicit null/error statuses.
3. Commit an immutable `codehealth-baseline.json` and a refreshed `codehealth-current.json`
   in this directory. Each row should contain the path, ownership/status, exact score or null,
   and reason for an unscored result. Include source revision and tool metadata at the top level.
   Store an inventory of all tracked paths and the scope rationale alongside the scores.
4. Generate the dashboard and prioritised backlog from the data. Report minimum, mean,
   count and proportion at 10.0, band distribution, coverage (scored/eligible), unresolved
   files, unsupported languages, and upstream-controlled paths. Use raw scores for banding.

| Band | Raw Code Health | Campaign milestone |
| --- | --- | --- |
| Red | Below 4.0 | Clear severe debt |
| Yellow | At least 4.0 and below 9.0 | Resolve substantial complexity |
| Green | At least 9.0 and below 10.0 | Finish remaining smells |
| Optimal | Exactly 10.0 | Protect from regression |

Track new, removed and moved files between sweeps. A split can increase the total number of
files and make the mean misleading. Record the health of all outputs and whether
responsibilities have become easier to understand. Keep default CodeScene rules stable,
and document any independently justified analyzer or rule changes with comparable before and
after sweeps. Re-run the full baseline-equivalent sweep after each wave and at completion.

## 3. Work in waves

Prioritise within each wave with Code Health, change frequency from Git/CodeScene hotspots,
dependency impact, availability of a behavioral oracle and verification cost. Renderer work
should begin with bounded, verifiable parts while stronger GPU regression evidence is developed.

| Wave | Outcome | Initial work |
| --- | --- | --- |
| 0 — Measure and calibrate | Trusted inventory, baseline, repeatable checks | Confirm CodeScene version, implement the sweep, establish clean reference builds and measure the test/capture baseline. Pilot a small test-covered near-10 file. |
| 1 — Clear red | Every maintained scorable file at least 4.0 | Start with severe, well-tested files and isolate coherent responsibilities of large modules. Address difficult renderer and runtime files through the evidence tracks below. |
| 2 — Clear yellow | Every maintained scorable file at least 9.0 | Work subsystem by subsystem, consolidate proven duplication, refine interfaces and resolve remaining architectural hotspots. |
| 3 — Finish green | Every maintained scorable file exactly 10.0 | Review the cheapest remaining smell first, retry previous plateaus on the current code, and develop recipes for stubborn findings. |
| 4 — Sustain 10.0 | Full sweep and verified behavior, ongoing safeguards | Cover every outstanding path and unsupported-code task, reconcile upstream dispositions, re-run verification matrix, enforce no regressions in ordinary changes. |

Every file selected in a wave should progress as far toward 10.0 as safe, verified recipes
allow. Band thresholds are milestones. Keep blocked tasks visible with their exact residual
score, finding and evidence needed to proceed. The campaign continues until they are resolved.

### Risk tracks

- **A — Host logic and deterministic data.** Path discovery, settings parsing, report generation,
  pure computations and tests. Fixture equivalence and unit tests can often support a complete
  uplift early.
- **B — Integration and guest runtime.** Launch lifecycle, saves, patching, threading, memory,
  input, online and DLL/SDK boundaries. Use platform builds, targeted integration tests and
  disposable fixtures for persistent state. Preserve timing, ordering, ABI and error paths.
- **C — GPU and visual output.** Rasterisation, shader recompiler, acceleration structures,
  ray tracing, temporal history, upscaling, frame generation and shaders. Use shader compilation,
  native/GPU tests, frame and resource trace comparison, performance benchmarks and playtesting.
  Risk varies within files. A pure metadata helper may use faster checks than a change to
  `RtBounce::Record` command scheduling.

See [VERIFICATION.md](VERIFICATION.md) for concrete gates and fixtures. Missing GPU hardware
or a game installation on an agent's machine is a recorded verification dependency. Continue
work on independently verifiable tasks and gather the outstanding evidence on a suitable host.

## 4. Run each task as an experiment

1. Select a backlog row. Refresh the detailed review and baseline on the actual working
   revision. Identify the function or responsibility, target finding, proposed recipe,
   related files, invariants and test coverage.
2. Run the relevant verification against the unchanged baseline. Use separate scratch state
   and reference/candidate outputs for any comparison.
3. Apply one recipe to one logical function or responsibility at a time. For an interface
   extraction or file split, the atomic unit includes all necessary declarations, callers,
   build entries and moved code. Keep every step reviewable and independently reversible.
4. Re-score and review all affected source paths, including new files and headers. Check the
   targeted finding as well as the numeric movement. Verify behavior and performance with
   the planned checks. Retain verifiable, measurable improvements.
5. Record the result in the backlog, including the recipe, scores, evidence, and rejected
   experiments. Repeat until 10.0 or an explicit unresolved dependency or plateau. Refresh
   the backlog and playbook as evidence accumulates.

The [playbook](PLAYBOOK.md) defines the allowed transformations and how to admit another.
Use one commit per independently verified step when commits are authorized. A wave can combine
several such commits into a reviewable branch. If multiple people or agents are authorized to
work concurrently, assign non-overlapping responsibility groups and use isolated worktrees.
Integrate and reverify each change set against its actual base before refreshing the ledger.

## 5. Definition of done

**Per task:** exact 10.0 for the target and its new or moved source files, no degradation
in affected healthy files, a detailed final review, passing applicable verification compared
with the unchanged baseline, and recorded evidence. Partial improvements may land in their
own safe increments, with the task still open.

**Per wave:** full updated sweep, comparison to its starting revision, change-set CodeScene
review, relevant public/dev builds and subsystem regression checks. Record deferred evidence,
plateaus, retained gains and lessons. Update baseline-comparison results on the integrated tree.

**Campaign:** all eligible maintained files score exactly 10.0 on a complete fresh sweep,
all other tracked paths have a reviewed disposition with unsupported maintained-code work
verified, and all applicable behavioral/build/performance evidence passes. Add or use
the CodeScene pre-commit and branch change-set safeguards, plus automated test and build
checks, to sustain the target. When checking an uncommitted patch, score its actual working
files rather than relying exclusively on a branch-versus-base comparison.

## Pre-commit quality gates

Install the [CodeScene CLI](https://codescene.io/docs/cli/command-reference.html) (`cs`),
authenticate it and ensure Python 3 is available. Enable the versioned hooks once per clone.

```sh
git config --local core.hooksPath .githooks
```

The [pre-commit hook](../../.githooks/pre-commit) runs two checks in order.

- **CodeScene** reads the actual staged Git blobs and compares existing source files to
  their prior `HEAD` versions, including Git-detected renames. New scorable files (including
  copies and newly scorable paths) must score exactly 10.0. An existing file must score at
  least its baseline score. It also runs `cs delta --git-hook --staged` to catch new findings.
  The hook blocks on regressions, unhealthy new files and analyzer failures. It reports
  files with no scorable code and skips unsupported file types, which remain covered by the
  verification matrix. Staged and unstaged source can differ safely for this check.
- **CodeRabbit** uses the optional [CodeRabbit CLI](https://docs.coderabbit.ai/cli) with
  `coderabbit review --agent --uncommitted --base-commit <HEAD> --gate major`. When installed,
  it blocks on major/critical findings or an incomplete review. Install and authenticate
  with `coderabbit auth login` (or the appropriate region/account). The hook requires the
  tracked working tree to match the index for this review, since CodeRabbit includes
  unstaged edits in its uncommitted scope. If the CLI is unavailable, the hook prints a skip
  message. For an explicitly approved one-off exception to the optional review (such as a
  service outage), set `SKIP_CODERABBIT=1` for the commit. The CodeScene gate still runs.

Run `.githooks/pre-commit` to exercise both gates on the current staged diff. Run
`python3 .githooks/code_health.py` to exercise the CodeScene gate alone (use `python`
instead if it selects Python 3). See
[CodeRabbit CLI exit and gate options](https://docs.coderabbit.ai/cli/reference#review).
Keep the CLI and repository rules consistent with the campaign measurements; these gates
complement the behavioral tests and the periodic full repository sweep.

## Campaign files

| File | Role |
| --- | --- |
| [BASELINE.md](BASELINE.md) | First complete scope and Code Health dashboard |
| [codehealth-baseline.json](codehealth-baseline.json) | Immutable baseline including provenance, individual statuses and exact scores |
| [codehealth-current.json](codehealth-current.json) | Most recent committed-tree sweep |
| [codehealth-queue.csv](codehealth-queue.csv) | Complete ranked debt queue, including upstream debt after maintained debt |
| [PLAYBOOK.md](PLAYBOOK.md) | Versioned recipe catalogue and evidence-based evolution process |
| [VERIFICATION.md](VERIFICATION.md) | Risk-specific baseline, build, game and renderer checks |
| [BACKLOG.md](BACKLOG.md) | Initial measured tasks, task template and progress ledger |
| [AGENTS.md](../../AGENTS.md) | Repository-wide guidance |
| [code-health-refactoring skill](skills/code-health-refactoring/SKILL.md) | Reusable agent task workflow |
