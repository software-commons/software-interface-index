# When two change logs mention the same method

An upgrade search for `sample.Entry.fetch` can turn up a correction to
`store.Entry.fetch`. Three occurrences of the short name in a paragraph
can come from a link label, its destination and ordinary prose. Reviewers
may also choose different byte boundaries for that paragraph. How many
references require a second look?

The [comparison tool](compare_mentions.py) groups already located
occurrences for inspection in the [interface study](RESEARCH_TASK.md).
It never fetches a document or decides whether two operations are the
same. All names and digests in the exercise are invented.

## Try a conflicting owner

Save this JSON as `mentions.json` outside the repository. Run the
following commands from the repository root in a shell with binary
input redirection. Python 3.12 needs only its standard library.

```sh
python -I -B research/compare_mentions.py < mentions.json
python -I -B -m unittest discover -s tests -p test_mentions.py
```

```json
{
  "subject": "sample.Entry.fetch",
  "first": [
    ["11111111111141118111111111111111", "2.0.0", "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", 200, 10, 90, "sample.Entry.fetch"],
    ["22222222222242228222222222222222", "2.0.0", "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", 200, 10, 90, null]
  ],
  "second": [
    ["33333333333343338333333333333333", "2.0.0", "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", 200, 10, 160, "store.Entry.fetch"]
  ]
}
```

Expect three occurrences in one `multiple` group. The first goes to
`subject`, the second to `unresolved`, and the third to `other` under
its full destination. Change the third start offset to 90. The intervals
now touch without sharing a byte. Expect two `one-sided` groups. Neither
result establishes an upgrade effect.

## Input and output

Use one UTF-8 JSON object of at most 8 MiB. Provide two lists, with at
least one occurrence between them. Preserve each original receipt, exact
query and byte range in its own permitted register. Keep a mapping back
to the original source and candidate for each occurrence. Each row holds
seven fields, in order.

1. Unique lowercase UUIDv4 with hyphens removed, identifying this hit.
2. Document edition with three dot-separated ASCII digit strings, up to
   32 characters in total. Preserve the spelling. Keep the effective
   version and publication date separately.
3. Lowercase SHA-256 of the whole unmodified payload.
4. Payload size in bytes, a positive integer less than 2 to the power 53.
   One digest must always have the same size.
5. Zero-based start byte of the passage, inclusive.
6. End byte, exclusive. Require a nonempty span within the payload.
7. Exact qualified reference target or `null` when unknown. For this
   comparison use only the same fully qualified spelling convention as
   the subject. Require at least three dot-separated ASCII identifiers
   with no leading digit and at most 256 characters in total. A short
   label alone supplies no target. Keep all rival readings under their
   own IDs and retain their common origin.

The output binds the submitted bytes by SHA-256. Groups never cross
edition strings or payload digests. Within that partition sort byte
ranges and join chains of strict overlap. The ends of a chain can be
disjoint. `one-sided` means one list supplied the entire group.
`multiple` means both lists contributed and there are more than two
hits. For one hit per side, distinguish `same-span` and `overlap`.
Keep every ID in its original list and sort it into exactly one target
category by literal comparison. Changes to casing, aliases, inherited
methods, re-exports and redirected references require separate review.

Exit 0 means the comparison ran. Exit 2 rejects malformed input or
arguments. Empty output on failure supplies no evidence. Verify the
source bytes, target resolution and edition externally. This tool
cannot distinguish identical mirrors, attest an owner's authority,
judge coverage or decide applicability. Recheck surrounding clauses,
prior editions and competing targets before proposing an identity.
Never transfer a call, outcome or correction on name or overlap alone.
There is no automatic path into the operation schedule or publication.
