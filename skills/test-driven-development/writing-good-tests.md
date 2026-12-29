# Writing Good Tests

**Load this reference when** writing tests, choosing doubles or deciding which checks to keep.

## Choosing Cases

Start from the outcome and inspect the cases already exercising it. Walk
one plausible wrong result through the suite. Where would it be detected?
If an existing check would catch it for the right reason, run that check.
If the suite would miss it, choose the input and observation that expose it.

- **Equivalent inputs.** Choose a representative when several values exercise
  the same rule with the same consequence. Repeated examples can still matter
  when they probe different encodings, units, platforms or histories.
- **Real boundaries.** If a batch can contain up to 100 records, acceptance
  at 100 and rejection at 101 catch different mistakes. A dozen ordinary
  sizes below the limit may add little. Use a shared case table when the
  setup and observation are the same.
- **Interactions.** A timeout followed by a successful retry can duplicate
  a write. Reproduce that sequence and check the resulting records. Tests
  of timeout handling and successful writes in isolation can both pass.
- **Independent guarantees.** The same dataset can support several checks.
  For example, the mean numerical error may stay within tolerance while two
  candidates swap order. If the ordering matters to the decision, verify it
  directly as well. Share the fixture and keep the failures distinguishable.

Diagnostics can be exhaustive when that helps locate a fault. For lasting
coverage, weigh the failures a check exposes, how quickly it identifies the
cause, and the cost of maintaining its setup. Keep systematic sweeps when the
requirement itself spans a range or rare combinations matter.

## Principle 1: Name the Break

**Which production change should make this test fail?** Describe the
specific mistake a future maintainer could make and its consequence.

**Derive expectations independently.** Use a hand-checked fixture, a known
invariant or an independent reference. Reusing the implementation to derive
an expected value can reproduce the same mistake on both sides.

```typescript
// ❌ Mirror assertion: the same builder computes both sides — always true
const expected = buildSearchQuery({ tag: 'urgent' });
expect(buildSearchQuery({ tag: 'urgent' })).toBe(expected);

// ✅ Hand-derived literal
expect(buildSearchQuery({ tag: 'urgent' })).toBe('tag:"urgent"');
```

**Check the public promise.** If the contract permits five retries, verify
that a persistent failure causes five retries and stops there. A private
constant can change during refactoring. Exact wording matters when callers
or readers rely on it as part of a published contract.

**Choose an observable result.** Run scripts against controlled inputs and
inspect outputs, side effects or exit codes. Exercise configuration through
its consumer. Evaluate agent instructions through [realistic decisions](../writing-skills/SKILL.md).
Human prose usually calls for a reader's judgment.

**Test what the project owns.** Check the route the application registers,
the query it sends or the payload it produces. Exercise a framework detail
when the application relies on a surprising behavior. For a forwarding
helper, check the first consumer-visible result. A helper that validates,
normalizes or enforces a rule can justify a focused test of its own.

For example, a plug-in extracts a document body and passes it to a session
hook. Reusing the extractor to build the expected body lets a truncation
affect both sides. Read the fixture independently and compare it to the
text actually returned by the hook. A small parser case can still catch a
different fault, such as dropping plain text with no metadata.

## Principle 2: Exercise the Owning Behavior

**Observe the component under test.** Check the effect the caller needs.
Assert the arguments, call count or order at a dependency boundary when
that interaction is part of the contract.

```typescript
// ✅ Real behavior
expect(screen.getByRole('navigation')).toBeInTheDocument();

// ❌ Mock existence
expect(screen.getByTestId('sidebar-mock')).toBeInTheDocument();
```

**Use a double at the right level.** Identify the side effects the test depends
on and keep those real where practical and within authorized, controlled
scope; isolate the slow, external, or unavailable operation at a suitable
boundary. An offline fake or stub is valid when it models the relevant
contract and the test still asserts the owning behavior. When the real
implementation is available and the boundary is unclear, inspect or exercise
it before choosing what to replace.

```typescript
// ❌ The mock swallows the config write that duplicate detection reads
vi.mock('ToolCatalog', () => ({
  discoverAndCacheTools: vi.fn().mockResolvedValue(undefined)
}));

// ✅ Mock only the slow server startup; the config write stays real
vi.mock('MCPServerManager');
```

**Make doubles specific.** Model the fields and semantics consumed by the
path, including those used downstream. Share setup where practical and make
responses distinguishable so taking the wrong branch fails the check.

**Keep test cleanup in test utilities.** Add lifecycle methods to a
production class when it owns the resource in ordinary use.

**Prefer real components over complex doubles when practical.** When double
setup obscures the test logic, misses methods required by the contract, or
breaks whenever its shape changes, use an integration test with real
components or a smaller boundary double.

## Test Portfolio Maintenance

Review the combined work from all contributors. Look for duplicate fixtures
and for failures that only occur when the parts interact. A single shared
check may cover several packages. Keep a local check too when it protects a
distinct contract or makes an expensive failure easy to locate.

| Purpose | Where the check belongs |
| --- | --- |
| Diagnose a failure or explore an assumption | Use a temporary workspace. Keep a versioned reproduction in project notes only when someone will need to repeat it. |
| Protect a supported behavior | Extend the nearest suite or case table. Share setup across cases and keep distinct failure modes visible. |
| Verify a real installation, device or service | Use the project's integration or acceptance workflow. For manual checks, record who runs them, when, and how to reproduce the result. |

Before retiring a costly fixture, identify any failure only it can detect.
Try a smaller case at the same boundary. If the risk still matters, keep the
working check until its replacement detects the failure. A private script
can support local verification. Upstream maintainers need a check they can
run or an explicit account of the remaining gap.

For example, a successful build with one MPI installation tells you little
about mixed installations. Start with a working setup, switch only the Fortran
compiler wrapper to another installation, and verify that setup rejects it.
Reuse existing wrapper fixtures where possible. Keep hardware tests for
questions that require real devices.

## Mutation Reasoning

When useful, mentally mutate the production code or run a targeted mutation
check to probe important break classes:

- Wrong constant or argument
- Wrong branch handler
- Missing state change or side effect
- Empty or default return
- Missing validation for zero, empty, nil, unauthorized, or malformed input

A mutation that no test catches is a useful signal to assess whether the
behavior is unprotected or the test is tautological. This is supporting design
evidence, not exhaustive proof for every test file or a prerequisite for
deleting a redundant test when the remaining contract coverage is clear.

## Quick Reference

| When you... | Do |
|-------------|-----|
| Write any test | Name the break it catches — a bug, not a decision |
| Build an expected value | Derive independently from the contract; not with the code under test |
| Test a script or document | Prefer execution or consumer checks; source assertions serve stable public text or machine-consumed structure, not incidental wording |
| Reach for a dependency test | Test your boundary contract, not their documented mechanics |
| Want to assert on a mocked element | Assert the owning behavior; use a controlled double when appropriate |
| Are about to use a double | Identify relevant side effects; choose a suitable boundary |
| Build a double response | Model the fields and semantics required by the contract |
| Need cleanup only tests use | Put it in test utilities |
| Watch mock setup balloon | Switch to an integration test with real components |
| Finish a test file | Review likely realistic mutations when useful |

## Warning Signs

- Setup and assertion share the same object, guaranteeing equality
- The test can fail only through a panic, crash, or missing selector
- The test fails on every intentional change, never on accidental breakage
- Expected values are hidden behind loops, builders, or helpers
- The test greps source text, or asserts a removed symbol stays removed
- The test would still matter if only the framework remained
- The test exists for coverage, checking no side effect or outcome
- An assertion checks a `*-mock` test ID, or fails if you remove the mock
- A method is called only from test files
- Double setup obscures the test, or you can't explain why the boundary is needed
- Mocking "just to be safe"
