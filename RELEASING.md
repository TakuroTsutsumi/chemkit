# Releasing chemkit

## Before building

- Confirm permission to distribute the code and the data listed in the README.
  Check the attribution and reuse terms for each source, including the color table.
- Check that the PyPI distribution name is `pychemkit` and the Python import is `chemkit`.
- Check the version in `src/chemkit/__init__.py` and the repository URLs.
  Confirm that the source and license links will be accessible to readers.
- Use a clean checkout and an empty `dist/` directory so only the intended
  version is included. Use an environment without other packages providing
  the `chemkit` import.

## Build and check

Run these commands from the repository root in a fresh virtual environment.

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/pychemkit-*
```

The default build creates a source archive and builds the wheel from that
archive. Inspect both archives for unexpected files. In a second fresh
environment, install the wheel and run the tests against the installed copy.

```bash
python -m pip install dist/pychemkit-*.whl pytest
python -m pip check
python -m pytest -q
python -c 'from chemkit.atom_info import AtomInfo; assert AtomInfo(["C"]).number() == [6]'
```

## Publish

Only after release approval, upload the two checked files from the build
environment with `python -m twine upload dist/pychemkit-*`. Use a PyPI API token at
the prompt and keep it out of the repository and shell history.
Check the project page, then install the released version in a new
environment and repeat the import check.

See the [Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
