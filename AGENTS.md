# Working on Bloodborne Path Tracing

The project has an ongoing [Code Health campaign](docs/refactoring/README.md) with the
goal of an exact CodeScene Code Health score of 10.0 for every maintained, scorable file.

## For changes to source code

- Read the relevant project documentation and tests. The Windows build and packaging
  workflow is documented in [packaging/windows/README.md](packaging/windows/README.md).
  The renderer is mapped in [docs/RT_SHADOWS.md](docs/RT_SHADOWS.md).
- Use CodeScene review and score tools on affected scorable files where available.
  Preserve existing health and aim for 10.0 in the code you touch. Review new headers,
  helpers and tests as well as the original files.
- Enable and respect the [pre-commit hooks](docs/refactoring/README.md#pre-commit-quality-gates).
  Existing files must retain their Code Health or improve, and new scorable files must
  achieve 10.0. CodeRabbit reviews staged changes when its CLI is available.
- Preserve guest ABI, Vulkan and shader contracts, numerical behavior, configuration
  semantics, save data, upstream provenance and licensing. Use the relevant test and
  build paths for the change. Report any evidence that could not be obtained.
- Keep the scope of a feature or bug fix focused on the requested work. Record unrelated
  debt for the campaign.

## For campaign refactoring

- Read [the campaign](docs/refactoring/README.md), [the playbook](docs/refactoring/PLAYBOOK.md)
  and the repository-local [code-health-refactoring skill](docs/refactoring/skills/code-health-refactoring/SKILL.md).
- Use the [backlog](docs/refactoring/BACKLOG.md) to select or claim a measured task.
  Capture the baseline before editing, apply a single recipe at a time, and check the
  complete affected change set after each step.
- Use [the verification matrix](docs/refactoring/VERIFICATION.md) to choose evidence
  appropriate to risk and platform. Keep behavior and performance inside the agreed
  baseline envelope.
- Record progress, rejected experiments, new recipes and remaining debt. A file below
  10.0 remains open, including when its next safe transformation is blocked.
- Keep user changes intact. Keep behavior fixes separate from refactoring and keep
  commits small when committing is authorized.
