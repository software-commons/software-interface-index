# Software Interface Index

Find out how to call a software command or API and what can change when you do.

The [adopted review process](ADOPTION.md) includes executable, synthetic examples for allow-overwrite, partial-import, resolve-retry-count. The charter below describes intended coverage. Scientific review, qualification and distribution remain open.

## Intended coverage

Versioned signatures, flags, defaults, return values, errors, side effects and deprecations.

Abstract abilities, grammar, product availability, wire protocols and compatibility between endpoints are outside scope.

## Illustrative questions

- Which exit status signals a partial import?
- Does repeating a request create another record?

## Compare a call across two editions

The call looks the same. What happens when a read is blocked?
[Compare the declaration, body and shared condition](research/sections.md)
in two invented manuals. Then try a redirect and see which comparisons
remain open. The exercise runs offline.

## Evidence and limitations

Publisher references, versioned declarations, change logs and controlled tests should distinguish promises from observed behavior. Undocumented effects remain uncertain.

[Software Commons knowledge architecture](https://github.com/software-commons/.github/blob/main/docs/KNOWLEDGE_ARCHITECTURE.md)

## License and attribution

For authorized original contributions, [Apache-2.0](LICENSE) covers code and tests. [CC BY 4.0](LICENSE-DATA) covers data and documentation. Credit Software Commons Software Interface Index contributors and retain individual credits. See [NOTICE](NOTICE) for attribution, exclusions and upstream terms. Existing grants and specific notices remain in effect.
