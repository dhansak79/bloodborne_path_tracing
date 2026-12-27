---
name: code-health-refactoring
description: Execute or plan measured Code Health refactoring toward exact 10.0 in Bloodborne Path Tracing, using the evolving campaign recipes and risk-specific verification. Use for campaign tasks, debt plateaus, and structural CodeScene findings.
---

# Refactor toward Code Health 10.0

Read the [campaign charter](../../README.md) for scope and milestones, the
[active recipes](../../PLAYBOOK.md) before editing, and the relevant part of the
[verification matrix](../../VERIFICATION.md). Use the [backlog](../../BACKLOG.md) as the
task and experiment ledger. These paths are relative to this skill.

## Workflow

1. Identify the user's task and actual working base. If continuing the campaign, select
   a measured, actionable backlog item. Check that the paths and baseline still match.
2. Use CodeScene `code_health_review` and `code_health_score` with absolute file paths.
   The fallback is `cs review <file> --output-format json` after calibration. Keep exact
   scores, tool version, specific findings and any unsupported/error status.
3. Choose one approved recipe, a bounded target function or responsibility, and the
   verification track. Read existing callers and invariants. Run the relevant reference
   checks before attempting a transformation.
4. Apply the smallest cohesive, behavior-preserving change. Preserve literals, types,
   evaluation order, side effects, ABI/layout, settings and resource lifetime. For a move,
   include the destination, declarations, callers and build membership as one step.
5. Review the entire diff and re-score all affected source files including introduced
   headers and tests. Execute the planned verification. A flat numeric score can conceal
   a genuine improvement in a large file, so check the detailed smell findings. Use the
   playbook's acceptance loop for the decision.
6. Repeat safe increments toward exact 10.0. If a file plateaus, record the remaining
   finding, failed experiments, current score and what would unlock the next attempt.
   Review earlier plateaus against current code and develop a candidate recipe using
   the evidence-based evolution process. Continue independent work when a task needs
   another platform or GPU to finish.
7. Update the ledger with evidence and lessons. At a wave boundary, refresh the complete
   sweep and run change-set review and integrated verification. Protect existing 10.0 files.

## Domain anchors

- `gpu/shadps4/` is part of the maintained renderer and recompiler scope. Classify imported
  components by provenance and local modifications. Keep third-party dispositions visible.
- `rt_bounce.cpp`, `rt_bounce.comp`, `vk_rasterizer.cpp` and the geometry/acceleration
  pipeline have shared resource and shader contracts. Preserve arithmetic, precision,
  host/shader layout, command order, barriers, temporal state and performance.
- `run.py`, `run.sh` and the Windows frozen launcher share settings and launch semantics.
  Check both forms where affected. Existing Python tests use `unittest`; native tests are
  explicit CMake targets. Use platform-aware verification and record unavailable checks.
- Unsupported shaders and scripts still have maintainability tasks and language-specific
  evidence. Record a null score and reason. A file below 10.0 stays open, even after partial gains.

Return a compact task report with before/after scores, changed findings, recipe, verification
results, remaining work and playbook lessons. Keep behavior fixes and scope changes separate.
