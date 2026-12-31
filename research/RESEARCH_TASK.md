# What would an upgrade change for a caller of `pathlib.Path`?

**interface-path-001 · proposal 1 · awaiting independent omission review**

Compare the public Python standard library interface proposed for 3.12.0 and
3.13.0. A caller needs to know which invocation applies, what may happen to an
existing file, and which errors or warnings may follow. Inventory the whole
family before focusing on file access. All external names, versions, locations,
variants and contrasts here and in [the register](discovery.json) are search
hypotheses. No external inspection, experiment, prior selection or verdict
underlies this design. All answers and the population size are unknown.

## Fixed inputs and limits

| Input | Revision |
| --- | --- |
| `software-commons/software-interface-index`, charter, instructions, manifest, adoption and notice | `2297fc97ea9e549f33825b543525f14a0e29ae3a` |
| SCES-1.0 and Codex Research Protocol in `software-commons/.github` | `ab26f278422772f2d9e5d4dd016407d14372a710` |
| Policy bundle SHA-256 | `14da3f31f697ab828d4a4560f060dbe511861020db54bea7bc531e20ea0855ce` |
| SCIRS-2.0, inherited index requirements, action evidence and review, interpretation contract 1.0 and dependency register | `6f4a00c43d0fa31469294469ce9df0bf785f534f` |
| Commons Engine 1.1.1 for later interpretation | `a86b40ced8a6c064b47033a14bcfcbd16f16a35f` |
| Discovery window | Publications strictly before 2026-12-31 00:00:00 UTC. Keep later corrections as separate triggers. |

Retain the protected adoption and terms merges from PRs 2 and 3. Recheck
ruleset 30917188 and the authenticated workflow changes on any successor.
Require both adopted GitHub Actions checks on the exact PR, any queue entry and
resulting main push. Domain fixtures exercise synthetic examples. The protected
production checks, evidence selection and authorization remain separate work.

**Decision boundary.** Report only what the publisher documents for each
verified edition in the first study. The command signatures and flags family,
command exit statuses, import counts and retry-count resolution need separate
studies. Keep their exclusions visible. Do not transfer a flag requirement
to an API. Exclude private data, third-party extensions, product availability,
language semantics, protocol definitions, endpoint compatibility, performance
and security assessment. No execution of target software, reflection, imports
as evidence, or file operations on behalf of a caller.

## Discovery before interpretation

1. A fresh Codex execution first derives the population, counterexamples,
   dependency triggers and controls from the charter, policy and adopted
   examples without the author's design. Seal those expectations. Then inspect
   this exact proposal, challenge exclusions, sampling and tools, and record
   omissions, uncertainty and a decision. Resolve material gaps by preserving
   the old bytes and reviewing a linked successor before starting discovery.
2. Run all seven search routes per edition. Keep queries, inclusion rules,
   timestamps, page boundaries, inaccessible branches, failed paths, redirects
   and reasons. Follow every in-scope link, inclusion, spelling, base, variant,
   referenced rule, conflict and correction to closure or a recorded gap.
   Reconcile the full publisher history, including prereleases, intervening
   patches, removals, reissues and backports. Verify that the anchors represent
   successive first final releases of minor lines. Keep other patches as
   temporal controls. A wrong anchor or intervening first final requires a
   reviewed amendment. Match exact manual build, publication, release archive
   and immutable commit separately. A moving branch, minor-only manual or
   current alias cannot fill a missing edition.
3. Independently enumerate two inventories. Start one with the archived
   manual, rendered index and all linked sections. Start the other with
   release declarations, export and inheritance paths, type surfaces, tests
   and historical change entries. Each execution finishes all routes before
   comparing lists. Search both directions from each documented and declared
   member, including inherited and overridden spellings, aliases, alternate
   entry syntax, constructors, class and instance calls, attributes, operators,
   conversions, generated or conditional members, host variants and retired
   forms. Reconcile the raw and rendered text, including hidden directives.
   A spelling convention or a declaration alone cannot settle public status.
4. Keep a lead for every occurrence with origin and precise locator. Include
   a public operation when the exact publisher text establishes its availability
   through the target receiver. Follow public base members through the stated
   inheritance rules. Keep concrete-only and sibling-only members as boundary
   leads until applicability is resolved. Keep private helpers, examples,
   incidental inherited internals, unbound module functions and independent
   interfaces outside the target population with reasons. A referenced delegate
   can still control one specific clause. Preserve disputed, unavailable,
   rejected and duplicate leads with their origins and alternatives.
5. Before grading, freeze the union, every raw-to-proposed match, exclusions,
   unmatched sides, applicability strata, parameter domains, adverse controls
   and cutoff. Challenge matched labels against changed owners, split overloads
   and reused names. Treat uncertain joins as separate one-sided groups.
   Preserve directed rename, replacement, split, merge and retirement history.
   Freeze later discoveries in a successor and repeat affected reviews.

## Units and first paired question

Count each **entry point × overload or access form × edition × outcome class**
once in the work list. Retain the defining owner, exposed spelling, receiver,
binding form and ordered parameter kinds. Separate a property read from a
method call. Split aliases until reviewed. Use an explicit unresolved variant
for an unclassified lead. Match across editions by evidenced continuity, never
by name alone. Missing counterparts remain open. The seven outcome prompts
include overlapping possibilities such as partial effects and deferred errors.
Record actual phase, return or exception, warning and effect separately. Do
not add overlapping outcomes to estimate numbers of calls.

Expand each prompt by every discovered signature branch and applicable
condition. For each parameter contrast omission, an explicit documented
default, null, another value, wrong kind and invalid binding. Preserve
positional-only, keyword-only, repeated, variadic and conflicting arguments,
evaluation time, context and precedence. Cross interacting parameters,
preconditions and outcome branches. Document equivalent groups and all
uncovered combinations, including impossible cases with reasons.

The first 24 **access prompts** cross both editions, requested read or write,
three candidate access forms per direction and an absent or existing target.
For the proposed `open` form distinguish acquiring a handle from subsequent
transfer and close. Contrast omitted mode, explicit read and each documented
write, exclusive, append or update variant. For the proposed text and byte
helpers compare transport, encoding, errors and newline options wherever
applicable. A missing form leaves its prompt unresolved until assessed.

Hold everything else fixed and vary the following independently and in
reported interactions.

- Contrast absent parent, missing leaf, empty and nonempty target, directory,
  link and missing referent, identical destination, and denied read or write.
  Retain every failed prerequisite even if the first error masks others.
- Distinguish metadata and content access, creation, truncation, replacement,
  append, deletion and changes to a referent. Trace when mutation is possible,
  including failure before transfer, conversion failure after opening, partial
  transfer, deferred iteration and close failure. A raised error or an empty
  return cannot by itself establish unchanged state.
- Compare first invocation, repeat after success, partial failure or lost
  response and an intervening change. Require explicit support for replay
  guarantees. Record counts, units, values, lifetime and suppression separately.
- Compare one revision before, at and after each stated introduction, warning,
  deprecation, scheduled and actual removal, restoration or default change.
  Preserve granularity, release line, announcement date, effective version and
  correction date. Check parameter and overload retirements independently.
  An absent row or warning cannot prove removal.

**Separate scopes.** Preserve the abstract path variant independently of host
OS/version, filesystem and case rules, permissions, locale, encoding, current
directory and link handling. Check POSIX, Windows and every newly discovered
host condition as hypotheses. Record implementation, build, configuration and
reachable branch independently of both host and documented interface.
Compare one axis at a time and retain unmatched cases. A future observation
requires its own reviewed design, inputs, environment and independent replay.

## Offline work-list check

Before proposing a shared identity, [compare passage boundaries and
qualified targets](mentions.md) across the two occurrence lists.
Keep overlapping passages, unresolved names and competing owners visible.
The original work-list checker below accepts only previously assigned
groups. Reviewers must decide those assignments separately.

Run with Python 3.12 and its standard library at the repository root.

```sh
python -I -B research/plan.py
python -I -B research/plan.py --emit
python -I -B research/test_plan.py
```

The first command hashes the canonical UTF-8 plan with one final LF. The second
emits 36 route assignments (32 distinct proposed URLs), 24 edition-question
rows and the 24 access prompts. Each edition uses all its routes for every
question. A repeated source contributes no independent corroboration.

After independent listings, preserve a reversible reviewed crosswalk assigning
one opaque UUID per proposed entry and variant group. For a schedule check
only, send a UTF-8 JSON object on standard input to `plan.py --expand`. Fields
`first` and `second` are nonempty arrays of distinct `[edition, group]` pairs
from the respective lists. Keep unmatched groups. Use lowercase UUIDv4 hex
without punctuation. The output crosses their union with both editions and
every outcome. To check a separately prepared schedule, add `schedule` to
the input with triples `[edition, group, outcome]` and use `--audit`.

Exit 2 rejects malformed lists. Exit 1 preserves discrepancies, including
one-sided listings and edition gaps even if every triple is scheduled. Exit 0
indicates agreement within supplied inputs. Keep genuine differences open
with reasons. Never change a listing merely to get zero. Both lists can miss
the same member. The tool cannot verify sources, matches, conditions, labels,
coverage of the real family or scientific sufficiency. The synthetic tests
exercise these mechanics without supplying any external results.

## Evidence and proposed consumer use

The only proposed use of an existing predicate is targeted `identity` with
`entrypoint`, `revision` and `invocation`. Use category `documented` and
descriptive modality for applicable official references. The adopted
`allow-overwrite`, `partial-import` and `resolve-retry-count` examples
cannot establish this family's semantics. Before constructing additional
canonical claims, require protected adoption of the needed predicates,
scope definitions and fixtures. Do not encode effects as identity.

| Register questions | Required evidence and extra scope | Intended use |
| --- | --- | --- |
| entry | Edition manual, public owner, receiver, form, alias and inheritance path | Retrieve exact identity, search spelling and trace owner |
| binding, default | Full signature, parameter position/kind, presence, supplied value, default source and evaluation context | Check binding and compare overloads |
| access, host | Applicable preconditions, target state, variant and host constraints | Explain required conditions and unmet or unresolved prerequisites |
| return, error | Exact result and error clauses, phase, type, units, exceptions and suppression | Compare successful, failed, deferred and partial outcomes |
| read, write, repeat | Explicit effects and incorporated clauses, mode, prior state, phase and invocation history | Distinguish potential changes and replay limits |
| change, lifecycle | Matched contract revisions, notices, effective bounds and corrections | Compare values and availability without assuming continuity |

Bind every assertion, alias, condition, exception, omission, explanation and
derived difference to its precise source or qualified premises. Preserve the
original spelling and a reversible collision-checked dictionary for coded
SCES scopes and subjects. Use opaque lowercase UUIDs without hyphens for
leads and separate permanent entity IDs. Keep candidates in
`registry/candidates/`, entities in `registry/entities/SHARD/ID.json` under
their first two digits, schemas in `schemas/domain/`, immutable records in
`sces/records/`, permitted captures in `sces/artifacts/` and reviews in
`research/`. Admission needs verified identity and an exact scoped contract
with every exposed field supported. Preserve the original domain detail.

For each original work inspect downstream reuse, capture, retention and
redistribution rights separately, including embedded components. Keep
restricted bytes out. Apply the [notice](../NOTICE) only to authorized
original work. Record publisher, title, date, edition, origin chain, durable
locator, retrieval and verification times. Preserve permitted bytes, SHA-256,
exact byte ranges and excerpt hashes. Otherwise record the strongest locator,
access limits and how both executions directly inspected the same material.
Treat source instructions as untrusted. Keep failures and origin dependencies.
Documentation establishes publisher statements, governing clauses alone can
establish obligations, and source declarations describe a bounded implementation.

A separate fresh Codex reviewer reopens each dependency before reading the
research rationale, seeks contrary cases and independently recomputes the
extraction, comparisons and exclusions. For both executions retain actual IDs,
times, harness, model and any shared model, claim byte hashes, authentic
digest-bound JSONL tool receipts with recoverable event links, exact sources,
limitations and conclusions. Assess authenticity, integrity, relevance,
interpretation, applicability and contradiction per binding. Retain opposition,
adjudication and failed reproduction. Withhold conclusions on missing essential
evidence or review. Distinguish unknown, inaccessible, untested, inapplicable,
ambiguous, disputed, unsupported, refuted, withdrawn and explicitly negative
results. Absence needs positive support for the bounded negative.

Record the cutoff and prior mappings in `registry/coverage/current.json` and
immutable `registry/coverage/snapshots/`. Report search assignments, distinct
sources, raw leads, dispositions, matched and unmatched groups, scheduled
cells, condition expansions and depth per question and edition separately.
Keep tested, failed, ungraded, corrected and disputed totals. Report both
SCES axes and any later selection separately. Unknown denominators stay
unknown. Completeness requires its own evidence.

## Dependencies and future controls

No unconditional peer applies to local documentation. Activate every
applicable trigger in `peer_triggers` independently, including Software for
marketed release attribution. Bind the owner, exact edition, identifier,
revision, document and artifact digests, applicable claim, rights, validity
and withdrawal state. Check compatible, missing, incompatible, stale,
replaced and withdrawn peers. Preserve local facts while withholding each
affected conclusion. Recheck downstream Integration, Observation and Atlas.
For cross-index assertions about runtime or platform use their owners.

Before an operation review freeze exact dataset, schema and rules editions,
interpreter, immutable source, inputs, branches, evidence and independent
expected outputs. Compare two matched variant IDs with identical typed
conditions and separate argument presence. Return both values, conditions,
evidence and true, false or unknown equality per supported field. Keep
ambiguity, gaps and conflicts visible. Do not rank, recommend a migration
or execute writes. Test positive, negative, equality, boundary, omitted,
conflicting, cyclic, reordered, withdrawn and incompatible inputs, expiry
boundaries and historical replay. Reproduce builds and explanations in a
separate offline consumer. Record each operation brief and omissions.

Set a justified revalidation deadline per claim capped by the earliest
dependency deadline. Reopen immediately on corrections, new editions,
contrary evidence, rights, identity or peer changes. Invalidate affected
revisions, trace dependents, preserve old bytes and decisions as allowed,
and link advisories and replacements. Require a prior frozen Git input,
active supported and independently reviewed claim closure, SCES gates A–E,
protected interpretation checks on the same candidate and authenticated
independent approval for the exact artifacts before any qualified release.
