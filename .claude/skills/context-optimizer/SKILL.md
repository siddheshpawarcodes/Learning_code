# Context Optimizer

## Objective

Optimize the Claude Code configuration to minimize token consumption
while preserving functionality, accuracy, safety, and project-specific behavior.

## Scope

Inspect:

- .claude/agents/
- .claude/skills/
- .claude/commands/
- .claude/context/

Do not modify application source code.

## Phase 1 — Discovery

Create an inventory of all:

- Agents
- Skills
- Commands
- Context files

For each item identify:

- Purpose
- Inputs
- Outputs
- Dependencies
- Files it reads
- Other agents/skills it references

Do not read unrelated application source code unless required to understand
a Claude configuration dependency.

## Phase 2 — Duplication Analysis

Identify:

- Duplicate instructions
- Repeated project architecture information
- Repeated coding rules
- Repeated requirement explanations
- Overlapping agent responsibilities
- Overlapping skills

Classify duplication as:

- Critical
- Useful
- Redundant

## Phase 3 — Token Analysis

For every agent and skill determine:

1. Does it load more context than necessary?
2. Does it read entire files unnecessarily?
3. Does it scan the repository unnecessarily?
4. Does it repeat information already available elsewhere?
5. Does it lack a stopping condition?
6. Does it perform unnecessary investigation?
7. Does it call multiple agents when one is sufficient?
8. Can instructions be shortened without losing meaning?

## Phase 4 — Optimization Strategy

Prefer:

- Targeted searches over broad scans
- Symbol searches over full file reads
- Shared context over duplicated instructions
- Short references over repeated explanations
- Incremental investigation over exhaustive investigation
- Existing context files over rediscovery
- One specialist agent over multiple overlapping agents

## Phase 5 — Safe Modification

Before modifying anything:

- Create an optimization plan.
- Identify expected behavioral changes.
- Identify possible regressions.

Do not remove instructions unless their behavior is preserved elsewhere.

Do not change project-specific rules without evidence that they are redundant.

Do not remove an agent or skill solely because it appears similar to another.

## Phase 6 — Validation

After optimization:

- Verify every agent still has a clear purpose.
- Verify every skill still has complete instructions.
- Verify commands still reference valid agents/skills.
- Verify references and paths are valid.
- Verify no required project rules were lost.
- Verify no circular dependencies were introduced.

## Phase 7 — Report

Generate:

- Files analyzed
- Files modified
- Files consolidated
- Duplicate instructions removed
- Estimated token savings
- Remaining optimization opportunities
- Potential risks
