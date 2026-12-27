# Verification and behavioral evidence

Maintainability evidence comes from CodeScene. Behavioral evidence comes from comparing a
known baseline and the candidate under matched conditions. Use the cheapest reliable evidence
for each transformation and widen the checks as the affected responsibility becomes riskier.

## Baselines and reproducibility

- Bind every task to the actual source revision (or record the exact dirty diff if applicable).
  For a branch comparison, capture its merge-base commit and rebuild/cache that reference.
- First exercise the unchanged reference with the chosen fixtures and configurations. Record
  pre-existing failures, skips, variance and unavailable dependencies. Keep baseline and candidate
  output directories separate. Use temporary settings, test saves and legal local game assets.
- Record OS, compiler/build configuration, analyzer version, GPU model and driver when relevant,
  game version/region, settings, input sequence, fixture hashes and commands. Check exit codes,
  verdicts and artifacts. A run that terminates early or exercises zero cases is incomplete.
- Compare outcomes and side effects, including order, error handling and resource ownership.
  Associate the evidence with the exact revision and task so that it survives context changes.

## Existing verification entry points

Run Python commands from the repository root. The current suite is based on `unittest`.
Choose tests by affected callers and dependency paths.

```sh
python -m unittest discover -s tests -p 'test_game_dir.py'
python -m unittest discover -s tests -p 'test_run_*.py'
python tools/check_launcher.py --quick
```

Use `python tools/check_launcher.py` on a supported desktop for the full launcher check,
including live checks. For settings, relevant tests include `test_shared_graphics_settings.py`,
`test_launcher_pt_settings.py`, and `test_run_settings.py`. For packaging and saves, find
`test_package_files.py`, `test_runtime_sources.py`, `test_save_backups.py`, and their callers.
Discover precise tests and prerequisites before execution. Some Python tests exercise Bash,
Linux or Windows APIs and need the matching environment.

Windows build commands from the [CLANG64 build guide](../../packaging/windows/README.md):

```sh
bash build.sh --dev
bash build.sh --public
cmake --build out/gpu --target rt-cache-policy-test
```

Run the built test executable as well as building it. Named test executables are defined in
[`gpu/CMakeLists.txt`](../../gpu/CMakeLists.txt) and many are `EXCLUDE_FROM_ALL`. Examples
include `rt-guard-test`, `rt-cache-policy-test`, `rt-sprite-marks-test`, `rt-exposure-test`,
`rt-camera-light-test`, `motion-shader-test`, `object-motion-cache-test`, `pt-quality-test`,
`command-buffer-test` and `shared-graphics-test`. Inspect their requirements and platform
guards. A default build alone does not execute these tests. Use the dev and public builds
when changing shared native code, conditional paths, shader sources or build membership.

For packaging changes use the [Windows packaging guide](../../packaging/windows/README.md)
and applicable package/manifest tests. A full package build, where warranted, should use fresh
staging and `--zip-only` or a dedicated `BB_PT_DIST_DIR` to protect active installations.

## Evidence by risk and subsystem

| Area | Invariants and checks |
| --- | --- |
| Host logic / CLI / launcher (A) | Unit tests and input/output/exception equivalence, launcher quick/live checks as applicable, environment and INI precedence, return codes, old settings compatibility and stable translations. |
| Runtime and guest ABI (B) | Native builds, applicable C/C++ runtime tests, sizes/offsets, syscall error values, guest memory and TLS mapping, lock ordering, deadlines, alignment, register and stack behavior, Linux/Windows differences. |
| Saves, patches, online, packaging (B) | Disposable data and integration fixtures, backups and restore, patch guards and region/version compatibility, online protocol behavior, provider API layout, file manifests, notices and isolated package checks. |
| Render orchestration (C) | Native/shader tests, same commands and pass/resource order, stage/access masks, barriers, layouts, descriptors, buffer ranges, acceleration structure lifetimes, frames in flight and temporal resets. Vulkan validation on a suitable GPU. |
| Path tracing and shader compiler (C) | Equivalent guest shader inputs and variants, host/shader interface layouts, specialization constants, generated shader compilation and SPIR-V validation (when applicable), fixed-input shader tests, scene captures and pass timings. |
| Upscaling / frame generation (C) | Render/output resolutions, jitter/motion vector conventions, history reset, UI composition, unsupported-device fallback, provider selection and synchronization. Test affected DLSS/FSR/native paths on matching hardware. |
| Unsupported languages and build/data | Maintainability review of pass/module boundaries, complexity and duplication. Use GLSL/HLSL compilation and validation, shell syntax and fixture runs, build/packaging dry runs where available, data round-trips and format checks. Track remaining work explicitly. |

## Renderer comparison workflow to develop in Wave 0

The [renderer guide](../RT_SHADOWS.md) and [path tracing settings](../PATH_TRACING.md)
describe the relevant pipelines. Reuse the existing frame-dump mechanism documented in the
[Windows build guide](../../packaging/windows/README.md) (`BB_FRAME_DUMP_TRIGGER`, `BB_DUMP_DIR`),
launcher benchmark helpers, GPU timing logs and existing [benchmark records](../benchmarks/).
There is currently no campaign-wide frame comparator or replay corpus verified for this fork.
Build a small corpus before using it as an acceptance gate.

1. Capture matched reference and candidate runs using the same game version, scene, save or
   reproducible input, camera, render and output resolution, preset, runtime toggles, driver,
   GPU, cache conditions and seed if supported. Isolate saves and settings. Capture several
   frames after controlled warm-up, including history reset and moving geometry.
2. Start with Hunter's Dream (baseline startup), the sewer and warehouse (existing benchmarks),
   and scenarios covering static indoor/outdoor lighting, motion, lamps, foliage, water,
   volumetric fog, and the original lighting path with F10 off. Add scenarios when a task
   touches an uncovered code path. Verify public controls and dev-only World Editor behavior
   where applicable, plus affected provider paths and fallback modes.
3. Compare discrete CPU outputs, deterministic shader fixtures, resource layouts and command
   traces exactly where possible. GPU stochastic shading, floating point and temporal passes
   may need numeric or image tolerance. First measure repeated reference runs to establish
   ordinary variance. Declare and justify comparison thresholds before viewing candidate results.
   Use image differences, absolute/relative errors or distributions alongside visual inspection.
   Keep artifacts for changed regions and timing outliers.
4. Compare frame times (median and tail), relevant GPU pass timings, stalls, VRAM/allocations,
   and any new validation warnings over repeated matched runs. Set acceptable variance with the
   reference measurements. A performance regression is a failed refactor until resolved.
5. For high-risk changes or integrated waves, run the wider scenario matrix and affected
   providers on hardware. Where inputs cannot be replayed reliably, record a repeatable manual
   test protocol with capture evidence and arrange a reviewer/playtester to execute it.

Use targeted fixture or capture comparisons per meaningful renderer step, with broader runs
at an integration boundary. Document limitations and missing coverage. Branches requiring
unavailable hardware evidence remain pending for that evidence while safer work continues.

## Mechanical guards to develop

Inspired by [3sx's refactor guard](https://github.com/codescene-research/3sx/blob/8f26d682b0da1dfa4ade6320e8117a1b58cc6783/tools/refactor_guard.py),
start with a language-aware comparison of literal values, enumerators, existing call counts,
changed signatures and movement across files. For pure moves, check function-body equivalence
and combined fingerprints across source/destination files. Add layout checks for guest and
host/shader structures and trace checks for order-sensitive GPU operations. Validate the guard
with deliberately changed constants, conditions, side effects, calls and moved code before
relying on it. A literal or call multiset alone cannot establish evaluation order, aliasing,
short-circuiting or execution equivalence. Review those through domain tests and the diff.

Start without a dedicated guard by inspecting the relevant diff and existing tests, recording
the actual evidence. Maintain the guard as its own testable tool and expand it with demonstrated
failure modes. Explore targeted mutation experiments after the oracle is established, drawing
on [3sx's mutation study](https://github.com/codescene-research/3sx/tree/8f26d682b0da1dfa4ade6320e8117a1b58cc6783/docs/refactoring/mutation-study)
to identify blind spots in the verification harness.

## Evidence record

For every task, record the baseline and candidate revision, affected paths, analyzer and scores,
commands, platform and fixtures, pass/fail/skip status, performance/capture comparisons when
applicable, and a link to any retained artifact. Distinguish test failures from unavailable
execution environments. Any additional dependency gets a concrete follow-up in the backlog.
