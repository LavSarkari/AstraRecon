# Contributing to AstraRecon

Thank you for your interest in contributing to **AstraRecon**! Whether you are fixing a bug, adding a new security tool plugin, improving documentation, or proposing a workflow enhancement, your help is welcome.

## Development Setup

AstraRecon uses **Python 3.11+** and [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`.

```bash
git clone https://github.com/LavSarkari/AstraRecon.git
cd AstraRecon

# Create venv, install dev dependencies, and run tests
uv run --extra dev pytest -q
```

Or with standard `venv` + `pip`:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
```

## Adding a New Tool Plugin

Built-in plugins live in `astrarecon/default_plugins/<tool_name>/plugin.yaml`.
Each manifest follows the `PluginManifest` schema in `astrarecon/core/models/plugin.py`:
- `id`, `name`, `plugin_version`, `stage`
- `binary`: `{ name, version_flag }`
- `inputs`: list of typed ports (`TargetDomain`, `FQDN`, `URL`, `Endpoint`, etc.)
- `outputs`: list of typed ports with `filename` and `format`
- `execution`: `{ args, timeout_seconds }`

## Pull Request Checklist

- [ ] Run the full test suite (`uv run --extra dev pytest -q`) and ensure all 66+ tests pass.
- [ ] Keep changes focused and add unit tests for new behavior in `tests/`.
- [ ] Update `README.md` or `CHANGELOG.md` if user-facing behavior or CLI flags change.
- [ ] Never commit credentials, API keys, or local session artifacts (`~/.astrarecon/`).
