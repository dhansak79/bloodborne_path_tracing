# Refactoring playbook

Version 0.1 · 2026-12-27

This is a living catalogue of transformations for the [Code Health 10.0 campaign](README.md).
The initial recipes adapt the experience recorded in the [3sx playbook](https://github.com/codescene-research/3sx/blob/8f26d682b0da1dfa4ade6320e8117a1b58cc6783/docs/refactoring/PLAYBOOK.md)
and its [playbook review](https://github.com/codescene-research/3sx/blob/8f26d682b0da1dfa4ade6320e8117a1b58cc6783/docs/refactoring/PLAYBOOK-REVIEW.md).
They are admitted for initial controlled use, subject to the stated preconditions and
[verification](VERIFICATION.md). They still need calibration on this codebase.

## Operating rules

- Begin with a fresh detailed CodeScene review. Choose a recipe for an identified smell.
- Apply one recipe in one small step. Preserve evaluation count and order, side effects,
  control-flow outcomes, numerical and literal values, types and lifetime. For intentional
  movements of code, compare the entire before/after group.
- Preserve interfaces and binary layouts at guest, shader, DLL and external binding boundaries.
  Keep file formats, environment/INI keys, defaults, localization keys and error behavior stable.
- Preserve shader execution and scheduling semantics, resource lifetimes, barriers, queue ownership,
  descriptor bindings, push constants, alignments, synchronization, precision and temporal history.
  Preserve the order of floating-point operations, samples and random-number updates.
- Treat bug fixes, tuning, dead-code removal with uncertain reachability, and changes to authored
  world settings or SDK revisions as separate work. Record findings discovered during refactoring.
- Test and re-measure after every step. New abstractions should have an intelligible responsibility
  and use existing concepts. Avoid adding trivial wrappers solely to influence complexity averages.

## Initial catalogue

| ID | Recipe | Typical CodeScene finding | Risk before domain checks |
| --- | --- | --- | --- |
| P | Named predicate | Complex Conditional | Low |
| G | Guard clause | Deep, Nested Complexity | Low to medium |
| E | Extract cohesive function | Bumpy Road Ahead, Brain Method, Large Method | Medium |
| C | Share identical code | Code Duplication | Low to medium |
| X | Extract dispatch arm | Complex Method, Brain Method | Medium |
| A | Parameter object | Excess Number of Function Arguments | Medium to high |
| S | Split by responsibility | Lines of Code in a Single File, Low Cohesion | Medium to high |

### P — Named predicate

Use when a compound condition has a clear domain meaning. Extract the full expression to a
private helper or a local boolean immediately at its original evaluation point. Retain
short-circuiting and evaluation count. In Python, arguments to a helper evaluate eagerly, so
pass the original objects and keep dependent lookups inside the expression. In C++, preserve
overloaded operators, conversions and reference lifetimes. A shader predicate must retain
uniformity and evaluation semantics.

Example: a condition that checks whether a temporal history buffer may be reused can become
`can_reuse_history(...)` with the original expression inside. Check false, true and each
short-circuit path. Re-review the helper for any shifted smell.

### G — Guard clause

Use when nested logic gates a single responsibility. An early `return` or loop `continue`
is admissible when it reaches the same outcome, including cleanup, `finally`, scope destructors,
labels and trailing actions. Preserve fallthrough values and side effects. Negate the whole
condition if necessary, paying special attention to NaNs and overloaded C++ operators. In shader
code, check uniform-control requirements for barriers and derivatives.

Review the original continuation and all exit paths. Check the empty, invalid and normal cases.

### E — Extract cohesive function

Use when a method contains a distinct computation, resource setup phase, report preparation or
validation step. Lift a contiguous block to a helper with a domain-specific name. Determine the
reads and writes, aliases, external calls, local lifetimes and original evaluation order. Preserve
the position of the call. Prefer one result or an existing, meaningful state object. Mutable
multi-output blocks need an explicit data-flow argument and adequate equivalence tests.

For C++ check reference/value types, moves, RAII, exception handling and allocator/lock scope.
For Python check scope, exception and context manager boundaries and laziness. For Vulkan
check the recorded command sequence and resource accesses, especially ownership transitions.

### C — Share identical code

Use for a contiguous repeated sequence with the same semantic role. Extract the identical
part and keep distinct setup, parameters and tails at their original call sites. Parameterise
a difference only when the identical behavior is demonstrated across it. Be especially
cautious with mirrored renderer passes that differ in binding, image layout, format, flags or
destination. Compare both paths, error cases included, before and after the extraction.

### X — Extract dispatch arm

Use when a large switch or conditional dispatcher handles independent cases. Extract a case's
body while keeping the original dispatch site and case labels. Preserve fallthrough, default
behavior, exhaustive coverage, nested `break` and `continue`, and any declarations whose
lifetimes cross a case boundary. For Python preserve ordered predicate evaluation. Table-driven
dispatch and state-machine changes involving indirect calls need a separate candidate recipe,
including ABI and performance evidence.

### A — Parameter object

Use for long internal parameter lists that describe a cohesive concept such as a frame input,
an extent or launch configuration. Prefer an existing suitable type. Retain each original type,
value, unit, ownership and default. Evaluate arguments at equivalent points, checking C++
evaluation ordering and any getters or mutations. Preserve external signatures using a small
adapter when needed. GPU structs, push constants, serialized data and guest types are fixed
contracts requiring layout evidence if touched. Review every resulting field, call site and
new header. Verify type/layout and caller equivalence.

### S — Split by responsibility

Use for large translation units or modules with genuinely separable concerns. Identify a
cohesive group of functions and its dependencies. Move implementations with their bodies intact
as the first step. Add necessary includes, declarations and CMake or frozen-launcher entries.
Preserve internal linkage and initialization order, ABI, compiler defines and public/dev variants.
Review the original and every destination file, including shared headers. Check cross-file
dependency direction and combined literals/calls, and build every affected configuration.
Apply further complexity reductions as separate steps.

## Acceptance loop

Record baseline and candidate measurements and verification for each step.

| Outcome | Decision |
| --- | --- |
| Score rises, targeted finding improves, and checks pass | Retain the step. |
| Score is flat but detailed review shows fewer findings or lower targeted complexity | Retain with measured evidence, if no health or behavior regression is introduced. This is common in large files. |
| Score falls temporarily | Keep an experiment isolated. Use the detailed review to understand the new findings and test a tightly bounded follow-up. Integrate only when the combined change restores health and delivers net improvement. |
| Score and targeted findings are unchanged | Discard the experiment or change approach. |
| Build, behavioral, layout, safety or performance evidence fails | Diagnose, repair or discard the experiment. |
| Score is below 10.0 and no existing recipe safely advances it | Record the remaining finding, attempted cuts, results and what evidence or recipe is required. Revisit after related improvements. |

When a file is split, compare all resulting files against the original findings, the combined
responsibilities and verification evidence. A score improvement that only moves a smell to
another file, adds meaningless functions, changes analyzer settings or omits source from the
inventory is unacceptable. Keep unsuccessful experiments out of the integrated tree while
preserving the evidence for future agents.

## How the playbook evolves

The catalogue is closed for routine campaign steps and open to evidence-backed extensions.
Treat a new transformation as a candidate experiment when existing recipes safely reach a
plateau. A candidate may be prototyped in an isolated, reversible diff with a stated hypothesis
and appropriate checks. The normal recipe discipline applies once the candidate is admitted.

1. Record the actual remaining CodeScene finding and why existing recipes cannot address it.
2. Propose a named recipe with its preconditions, smallest transformation, forbidden cases and
   verification method. Identify which risks require a human or specialist review.
3. Measure a baseline and candidate on a real target. Capture exact score changes, details of
   findings, all affected files, test/build results, capture or benchmark evidence, and what
   would have caught a bad transformation. Use a second representative occurrence or a
   counterexample when generalising from a successful first experiment.
4. Record the decision in the recipe history below and in the task record. Promote a
   well-supported, independently reviewable transformation to the active catalogue. A recipe
   that changes an established semantic or interface contract requires an explicit separate
   decision about that contract. If results are inconclusive, keep the experiment open.
5. Revise, narrow or retire recipes when later evidence reveals a failure mode. Preserve the
   old decision and evidence so agents can recognise stale advice. Keep the skill entry point
   short and link to this page for the detailed rules.

Candidate recipes for later investigation include table-driven uniform scans, splitting
shader passes, pure computation extraction from command recording, and explicit render-state
objects. Each is a hypothesis pending a real measured example, an appropriate behavioral
oracle and evidence that the resulting code has clearer responsibilities.

### Recipe experiment record

Use this template in the backlog or a linked task report.

```markdown
### Recipe candidate <name> — <date>
- Task, revision, paths, finding and score before
- Why current recipes plateaued
- Precondition and proposed transformation
- Domain invariants and counterexamples
- Candidate scores and review differences (all affected files)
- Baseline/candidate verification commands, environment and results
- Cost, rejected alternatives and observed failure modes
- Decision (candidate / admitted / revised / retired) and evidence links
```

### Recipe history

| Date | Recipe | Decision and rationale |
| --- | --- | --- |
| 2026-12-27 | P, G, E, C, X, A, S | Initial catalogue adapted from 3sx. Controlled local pilots pending. |
