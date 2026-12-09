# T010 structural validator

Run from this directory:

    python validate_t010_contract.py
    python -m unittest -v

Uses Python standard library only. Checks JSON parseability, declared schema draft, template shape, candidate register fields, unique link IDs, world/status vocabularies, canonical ID syntax and the rule that an active link must have both producer and consumer T009 IDs.

It does not implement a complete JSON Schema Draft 2020-12 validator and does not establish scientific causality, dimensional correctness, legal rights, expert approval or runtime interoperability. Those require separate evidence and tests.
