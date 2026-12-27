# Changelog

All notable changes to **AstraRecon** are documented in this file.

## [0.2.2] - 2026-12-27

### Security
- Added path traversal containment (`_safe_session_dir`, `_safe_node_id`) on all `/api/session/<id>*` routes in `astrarecon/web/server.py`.
- Restricted CORS `Access-Control-Allow-Origin` to localhost/same-host origins and enforced origin checks on state-changing `POST`/`DELETE` endpoints.
- Added plugin name validation, directory containment, and `yaml.safe_dump` `PluginManifest` serialization in `POST /api/plugins/custom`.
- Validated upstream `proxy` URL schemes in `POST /api/scan/start` and escaped dynamic IDs in `astrarecon/web/static/app.js`.

### Fixed
- Fixed `--skip` in `astrarecon/cli/scan.py` to rewire upstream edges to downstream targets instead of orphaning downstream nodes.
- Wired `--diff-only` to `builtin.delta_engine` against the latest completed baseline session.
- Fixed CAS cache in `astrarecon/core/execution/runner.py` to restore all output ports, set `checkpoint.cache_hit = True`, and key on detected tool versions.
- Fixed completed `fast`/`vuln` session detection (`latest_total`) and `sessions list` column widths.
- Implemented `astrarecon cache prune` (`ContentAddressedStore.prune_cache`).
- Fixed `console.py` `export ai` (`export_ai`), `use plugin/<name>`, and `clear`.
- Added `stdin_path` support in `ProcessRunner` for `source: stdin` plugins (e.g., `waybackurls`) and Windows `.bat`/`.cmd` execution support.
- Polished Web UI header wrapping, Light Mode input contrast, 4-column Arsenal KPI grid, and JS log/export/delete handlers.

## [0.2.1] - 2026-12-27

### Added & Changed
- Added live WSL2 CLI demo GIF, WSL2 terminal screenshots, and motion-graphics introduction video (`assets/astrarecon-intro.mp4`).
- Configured `astrarecon/__init__.py` as single source of truth for version via Hatchling dynamic versioning.
- Hardened `.github/workflows/publish.yml` with tag-to-version verification and `pytest -v` pre-publish gate.

## [0.2.0] - 2026-09-26

### Added
- Visual DAG Canvas & lightweight stdlib Web Dashboard (`astrarecon ui`).
- Interactive Metasploit-style console (`astrarecon -i` / `astrarecon console`).
- Multi-tool 12-stage default DAG pipeline with `fast`, `passive`, and `vuln` presets.
- SHA-256 Content-Addressed Storage (CAS) and AI Distillation Bundles.
