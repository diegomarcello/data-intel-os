# Contributing

Contributions are welcome. By sending one, you license it under the terms in `LICENSE`.
Only send work that you, or your employer, have the right to share.

1. Create a branch.
2. Follow [CONVENTIONS.md](CONVENTIONS.md) and the [skill authoring standard](SKILL-AUTHORING-STANDARD.md).
3. Update the plugin README, `CHANGELOG.md` and `docs/content/`.
4. Build and test:

```bash
python3 docs/build.py
python3 -m unittest discover -s tests
claude plugin validate <folder>
```

5. Open a pull request and wait for CI.
