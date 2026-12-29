---
name: writing-skills
description: Use when creating, editing, or validating a reusable agent skill or its supporting guidance.
---

# Writing Skills

A skill is a reusable technique, workflow, or reference. Write clear, positive guidance that helps an agent achieve the target outcome, and validate it with checks proportional to its impact.

## 1. Define the Purpose and Scope

1. State the user-facing outcome, trigger conditions, and key operational trade-offs.
2. Check existing skills and references so each workflow has a single authoritative owner and links to related skills instead of duplicating them.
3. Choose a proportional validation method:
   - **Reference skill**: verify discovery metadata, relative links, examples, and command accuracy.
   - **Behavioral skill**: [replay real work](testing-skills-with-subagents.md) from the point where the agent must decide what to do. Compare the actions and results with and without the guidance when feasible.
   - **Structural contract**: run targeted checks on frontmatter, routing identifiers, or helper scripts.

## 2. Structure the Skill

Keep `SKILL.md` concise and action-oriented:
- **Frontmatter**: `name` and a specific `description` in the skill's working language so the agent knows when to load it.
- **Core workflow**: Organize steps in the order the work actually happens (Goal → Action → Verification/Outcome).
- **One complete example**: Show a realistic positive path that illustrates the key judgment.
- **Progressive disclosure**: Put detailed CLI flags, platform adapters, or domain tables in `references/` or helper scripts.

Guide behavior through concrete actions, observable criteria, and trade-offs. Reserve explicit prohibitions for real safety, credential, data-loss, or external-publishing boundaries.

## 3. Validate and Refine

Run the narrowest check that verifies the change. If testing reveals a gap, refine the step that caused it and recheck. When both versions work, consider dropping redundant guidance. Keep differences that improve the outcome or reduce the effort required to reach it. Commit, deploy, or sync changes when the task scope includes those actions.

For general authoring patterns, see [anthropic-best-practices.md](anthropic-best-practices.md) and [persuasion-principles.md](persuasion-principles.md).
