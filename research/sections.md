# What changed when the declaration stayed the same?

Two invented manuals show the same call and the same `[entry]` label.
Which passage would you read before deciding how to handle a blocked read?

Save the following object as `sections.json` outside the repository.
All names, text and observation IDs belong to this exercise. The hashes
are computed from the invented UTF-8 documents.

~~~json
{
  "subject": "sample.Entry.fetch",
  "first": {
    "id": "3333333333334333a333333333333333",
    "edition": "2.0.0",
    "route": "direct",
    "target": "sample.Entry.fetch",
    "document": "Only saved entries.\n[entry]\nsample.Entry.fetch()\nBlocked reads raise.\n",
    "sha256": "0ce39d795383348475c1e395dec71482bcad69dbb880dfc17a832e50fc0ced6e",
    "declaration": [28, 49],
    "body": [49, 70],
    "condition": [0, 20]
  },
  "second": {
    "id": "4444444444444444b444444444444444",
    "edition": "2.0.1",
    "route": "direct",
    "target": "sample.Entry.fetch",
    "document": "Only saved entries.\n[entry]\nsample.Entry.fetch()\nBlocked reads return null.\n",
    "sha256": "c1fb3114784f6d6d8c212ac5f24a8a40c3263e212b070e42dd2f898d83f94762",
    "declaration": [28, 49],
    "body": [49, 76],
    "condition": [0, 20]
  }
}
~~~

From the repository root, use a POSIX shell and Python 3.12 with its
standard library. Substitute the saved file's path.

~~~sh
python -I -B research/compare_sections.py < /path/to/sections.json
python -I -B -m unittest discover -s tests -p test_sections.py
~~~

Look at `comparison` first. The declaration and the condition shared by
several methods both show `same-bytes`. The body shows `different-bytes`.
Review the new wording about blocked reads before inferring anything
about the caller. The helper only compares bytes. Both records above
skip the label at offsets 20 through 27. Its text alone cannot identify
the declaration or the rule that follows.

## Try a second change

Replace the entire `first` record with the following invented edition.
Keep `second` as it was. The body now matches even though it moved.
The declaration and shared condition both changed. The tool preserves
your order, even when you supply the later edition first.

~~~json
{
  "id": "55555555555545558555555555555555",
  "edition": "2.1.0",
  "route": "direct",
  "target": "sample.Entry.fetch",
  "document": "Also staged entries.\n[entry]\nsample.Entry.fetch(fresh)\nBlocked reads return null.\n",
  "sha256": "0082e4cd0d0fe92a8bc5c385e367b7afebe401bc650aea82c310795b3a143f2a",
  "declaration": [29, 55],
  "body": [55, 82],
  "condition": [0, 21]
}
~~~

Try setting only `condition` to `null`. That comparison becomes
`unresolved`. Next replace `first` with this observation of a redirect.
All three comparisons are now unresolved, even with the expected name.

~~~json
{
  "id": "66666666666646669666666666666666",
  "edition": "2.1.0",
  "route": "redirected",
  "target": "sample.Entry.fetch"
}
~~~

## How to choose passages

* Use distinct observation IDs and distinct three-part editions in the
  [same spelling conventions as the occurrence tool](mentions.md).
  Each ID is a lowercase UUIDv4 without hyphens. Edition labels contain
  three dot-separated runs of ASCII digits, at most 32 characters total.
  Preserve each original source locator and edition binding separately.
* Set `subject` to the full name including its owner. For each observation
  set `target` to the actual qualified spelling or `null` if unresolved.
  Names have at least three dot-separated ASCII identifiers, at most 256
  characters total. Each identifier starts with a letter or underscore
  and can also contain digits. Another owner or case blocks comparison.
* Use the exact fields shown. A `direct` record carries the whole original
  UTF-8 document as a JSON string and its lowercase SHA-256. Preserve
  line endings, whitespace and Unicode spelling. The digest covers the
  decoded document bytes, including any final newline. `missing` and
  `redirected` records have only the four fields in the last example.
  Neither route implies removal of a member.
* Select the full declaration, its own explanatory body and one shared
  condition that may affect the call. Give each as a nonempty interval
  of byte offsets into the document, starting at zero and excluding the
  end offset. Use `null` for any unavailable passage. Use character
  boundaries. Spans may touch and must be disjoint. The declaration
  precedes the body. Repeat separately for other shared conditions.

## Reading the record

The [offline helper](compare_sections.py) accepts one UTF-8 JSON object
up to 8 MiB, with distinct keys and no command arguments. It verifies
each supplied document digest and reports the size, ranges and computed
passage hashes without printing the document. A non-null `barrier` on
either side withholds all comparisons. Otherwise a missing range withholds
only that part. `input_sha256` covers the entire request exactly as read.
Exit 0 means the comparison ran. Invalid input exits 2 with empty stdout.

Use invented examples here. The tool opens no sources, follows no links
and cannot verify the owner, publication history, authority, scope or
completeness of a supplied passage. Even a formatting edit changes bytes.
Equal passages can omit an important rule elsewhere. Keep the original
observations and inspect competing targets separately. Results stay
ungraded and cannot change the [study work list](RESEARCH_TASK.md).
