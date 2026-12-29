---
name: systematic-debugging
description: Use for non-trivial bugs, test failures or unexpected behavior whose cause is unclear. Obvious typos, syntax errors and known configuration fixes can be handled directly.
---

# Systematic Debugging

Investigate enough to explain the failure and choose a repair. Combine observation, a specific hypothesis, and a discriminating check rather than stacking speculative fixes.

## 1. Observe the Failing Path

Read the error output and stack trace, reproduce the symptom when practical, and check recent changes and actual inputs. Distinguish product defects from environment or test-setup issues before modifying production code.

In a multi-layer system, trace the value or state from producer to consumer and inspect the first point where actual output diverges from expectation. Add temporary diagnostic logging at that transition rather than instrumenting every component, and compare against a working path when helpful.

Example: a request succeeds in a direct local call but fails through a launcher. Inspect the actual arguments, working directory, and environment variables passed across the launcher call before changing the request handler.

## 2. Test a Discriminating Hypothesis

State the likely cause and what observation would distinguish it from an alternative. Start with available traces. Choose a reversible experiment that preserves the triggering conditions, changing one relevant factor at a time where practical. A smaller reproducer is useful when it still exhibits the fault. If a failure only appears under load, preserve that load in an authorized replay or use a controlled schedule that recreates the same ordering. A successful serial run leaves the concurrent case open.

When an experiment disproves the hypothesis, use the new observation to narrow the next check or adjust the diagnostic approach. For recurring symptoms, compare failing and successful paths across incidents to test whether they share an upstream cause; use the [retrospective guide](../using-superpowers/references/retrospective.md) when the improvement spans multiple incidents or workflow stages.

## 3. Repair and Verify

Fix the identified cause within the task scope. For behavior changes, use [test-driven-development](../test-driven-development/SKILL.md) to verify that the relevant check distinguishes the failing state from the repair. For trivial or non-code fixes, check the symptom directly. Revisit the original failure conditions and affected callers. Retire temporary probes once the cause and repair are clear. Report the evidence and any remaining gap via [verification-before-completion](../verification-before-completion/SKILL.md).

If fixing the root cause requires changing a product or architectural decision, present the diagnosis and options to the user while continuing any independent work.

## Diagnostic References

- [Root-cause tracing](root-cause-tracing.md): trace a bad value backward from symptom to origin.
- [Condition-based waiting](condition-based-waiting.md): synchronize tests on observable states instead of arbitrary sleeps.
- [Defense in depth](defense-in-depth.md): place validation at distinct trust or caller boundaries where needed.
