<p align="center">
  <img src="logo.png" width="360" alt="AstraRecon Logo" />
</p>

<h1 align="center">AstraRecon</h1>

<p align="center">
  <strong>Visual Recon Workflow Engine</strong><br>
  <em>Linux-first, DAG-orchestrated reconnaissance with persistent sessions, CAS caching, multi-tool fan-out, and AI-ready exports.</em>
</p>

<p align="center">
  <a href="https://pypi.org/project/astrarecon/"><img src="https://img.shields.io/pypi/v/astrarecon?color=1DA1FF&style=flat-square" alt="PyPI Version"/></a>
  <img src="https://img.shields.io/badge/Python-3.11%2B-blue?style=flat-square" alt="Python 3.11+"/>
  <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20WSL-1DA1FF?style=flat-square" alt="Linux | WSL"/>
  <img src="https://img.shields.io/badge/Architecture-DAG%20(Kahn's%20Sort)-22C55E?style=flat-square" alt="DAG Architecture"/>
  <img src="https://img.shields.io/badge/UI-Rich%20Live-1DA1FF?style=flat-square" alt="Rich Live UI"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square" alt="License: MIT"/></a>
</p>

---

## What is AstraRecon?

**AstraRecon** is not another wrapper around security binaries. It is an autonomous, graph-based **recon workflow engine** built for modern security engineers, red teams, and bug bounty hunters.

It executes complex fan-in and fan-out reconnaissance pipelines using a directed acyclic graph (DAG) scheduler — zero terminal spam, zero lost state, and zero redundant re-execution.

---

## Highlights

| Feature | Description |
| :--- | :--- |
| **Full 12-Stage Pipeline** | End-to-end autonomous recon by default: subdomain fan-out, deduplication, DNS probing, port scanning, web probing, deep crawling, archive retrieval, and automated vulnerability scanning. |
| **Workflow Presets** | Instant flexibility via `--workflow` presets: `default` (full 12 stages), `fast` (quick triage), `passive` (non-intrusive), and `vuln` (targeted vulnerability checks). |
| **Fault-Tolerant DAG** | Dynamic ready-frontier scheduling via Kahn's topological sort. If an optional passive tool encounters a timeout, downstream aggregators proceed gracefully. |
| **Persistent Sessions & Resumption** | Atomic node checkpoints allow interrupted or aborted scans to resume instantly with zero duplicate API or network work. |
| **Complete Session Lifecycle** | Full session management: list, inspect, prune old runs, or clear historical sessions with `astrarecon sessions clear` or `--clear`. |
| **Content-Addressed Cache (CAS)** | SHA-256 blob store keyed on tool version + configuration + input hash completely bypasses re-running identical steps. |
| **Rich Live UI** | In-place terminal viewport with real-time spinners, execution timers, and live item counters — zero scroll buffer spam. |
| **AI Distillation Bundles** | Compresses raw scan outputs into token-budgeted prompt bundles ready for GPT-4o, Claude 3.5 Sonnet, and Gemini 1.5 Pro. |

---

## Default Multi-Tool Pipeline Architecture

When you run `astrarecon scan <target>`, AstraRecon automatically constructs and dispatches the full 12-node reconnaissance pipeline:

```mermaid
flowchart TD
    TI["1. Target Input"] --> SG["2. Scope Guard"]

    subgraph SUBDOMAINS ["Phase 1: Subdomain Discovery (Parallel Fan-Out)"]
        SG --> SF["Subfinder (Passive API)"]
        SG --> AF["Assetfinder (Cert Transparency)"]
        SG --> AM["OWASP Amass (Active/Passive DNS)"]
    end

    SF --> UD["3. Union Dedupe"]
    AF --> UD
    AM --> UD

    subgraph PROBING ["Phase 2: DNS & Attack Surface"]
        UD --> DX["4. DNSX (Multi-Resolver)"]
        DX --> NB["5. Naabu (Port Scanner)"]
        DX --> HX["6. HTTPX (Live Web Prober)"]
    end

    subgraph DISCOVERY ["Phase 3: Deep Crawling & History"]
        SG --> GAU["7. GetAllUrls (gau - Archives)"]
        HX --> KT["8. Katana (Active Web Crawler)"]
    end

    subgraph VULNS ["Phase 4: Vulnerability Assessment"]
        HX --> NC["9. Nuclei (Tech-Matched Scanning)"]
    end
```

---

## Live CLI Demo (WSL2 / Linux)

<p align="center">
  <img src="assets/cli-live-demo.gif" alt="AstraRecon Live WSL Terminal Scan Demo" width="860" />
</p>

> 🎬 **Introduction Video:** Watch the motion-graphics overview with audio in [`assets/astrarecon-intro.mp4`](assets/astrarecon-intro.mp4).

---

## Interface Tour (CLI-First)

### 1. Live Scan Dashboard & Post-Scan Summary — `astrarecon scan`

Real-time in-place Rich viewport with topological stage tracking, elapsed timers, item counts, and automatic AI distillation export:

<p align="center">
  <img src="assets/cli-scan.png" alt="AstraRecon Live Scan Dashboard in WSL" width="860" />
</p>

### 2. Interactive Reconnaissance Shell — `astrarecon -i`

Persistent interactive console with Tab completion, workflow/plugin switching, and live option inspection:

<p align="center">
  <img src="assets/cli-console.png" alt="AstraRecon Interactive Console in WSL" width="860" />
</p>

### 3. Environment & 13-Tool Arsenal Doctor — `astrarecon doctor`

Instant verification of Python/Go runtimes and all 13 security tool binaries:

<p align="center">
  <img src="assets/cli-doctor.png" alt="AstraRecon Environment Doctor in WSL" width="860" />
</p>

### 4. Startup Overview — `astrarecon`

<p align="center">
  <img src="assets/cli-startup.png" alt="AstraRecon CLI Startup Overview in WSL" width="820" />
</p>

### 5. Existing Session Detection & Quick Actions

When previous recon runs exist for the target, AstraRecon presents an interactive menu with instant resumption, viewing, and clearing options:

```text
╭─ ASTRARECON ─ Existing Sessions Detected ───────────────────────────────────╮
│                                                                             │
│  Found 2 existing recon session(s) for target 'example.com':                │
│                                                                             │
│  [1] 2026-09-26-002-example-com   5m ago   ● Completed     12/12 stages done│
│  [2] 2026-09-26-001-example-com   2h ago   ● Interrupted    7/12 stages done│
│                                                                             │
│  Actions:                                                                   │
│  [v] View results for latest session                                        │
│  [r] Resume / re-run latest session                                         │
│  [f] Start a fresh scan (create new session)                                │
│  [c] Clear all existing sessions for 'example.com' and start fresh          │
│  [q] Cancel and exit                                                        │
│                                                                             │
╰─────────────────────────────────────────────────────────────────────────────╯
```

### 3. Post-Scan Summary & Results Table

```text
╭──────────────────────────────────────────────────────────────╮
│                                                              │
│   ✔ Scan Completed for example.com in 00m 42s                │
│   ──────────────────────────────────────────────────         │
│   Session ID          2026-09-26-002-example-com             │
│   Subdomains          216                                    │
│   Live HTTP Hosts     48                                     │
│   Vulnerabilities     3                                      │
│   AI Export Bundle    ~/.astrarecon/sessions/.../exports     │
│                                                              │
│   Run 'astrarecon export ai 2026-09-26-002-example-com'      │
│   to inspect the prompt bundle.                              │
│                                                              │
╰──────────────────────────────────────────────────────────────╯
```

---

## Workflow Presets

Choose the ideal balance of speed and depth using `--workflow` (`-w`):

| Preset | Command | Included Stages | Best For |
| :--- | :--- | :--- | :--- |
| **Default / Full** | `astrarecon scan target.com` | Target Input, Scope Guard, Subfinder, Assetfinder, Amass, Union Dedupe, DNSX, Naabu, HTTPX, GAU, Katana, Nuclei | Complete surface mapping and vulnerability discovery |
| **Fast** | `astrarecon scan target.com -w fast` | Target Input, Scope Guard, Subfinder, DNSX, HTTPX | Rapid asset triage in under 30 seconds |
| **Passive** | `astrarecon scan target.com -w passive` | Target Input, Scope Guard, Subfinder, Assetfinder, Amass, Union Dedupe, GAU | Stealthy, non-intrusive OSINT and archive discovery |
| **Vulnerability** | `astrarecon scan target.com -w vuln` | Target Input, Scope Guard, Subfinder, DNSX, HTTPX, Nuclei | Direct security audits on resolving live endpoints |

---

## Integrated Arsenal (13 Tools)

AstraRecon orchestrates 13 industry-standard reconnaissance tools via declarative YAML manifests:

| Category | Tool | Description |
| :--- | :--- | :--- |
| **Subdomain Enumeration** | `subfinder` | High-speed passive subdomain enumeration via passive APIs |
| | `assetfinder` | Finds domains and subdomains from Certificate Transparency logs |
| | `amass` | In-depth network mapping and recursive DNS enumeration |
| | `subenum` | Automated subdomain harvesting shell script |
| **DNS Resolution** | `dnsx` | Multi-resolver DNS probing & wildcard filtering |
| **Port Scanning** | `naabu` | Fast TCP port scanner for network service discovery |
| **Live Probing** | `httpx` | Live web server probing, title extraction, and tech profiling |
| **Deep Crawling & Archive**| `gau` | Fetches historical URLs from Wayback, AlienVault & Common Crawl |
| | `katana` | Active JavaScript crawling and dynamic endpoint discovery |
| | `waybackurls` | Historical URL harvesting from the Wayback Machine |
| **Endpoint Extraction** | `linkfinder` | Python AST endpoint extraction from `.js` files |
| **Vulnerability Scanning** | `nuclei` | Fast, template-based vulnerability assessment with auto tech-detection |
| **XSS Testing** | `dalfox` | Parameter analysis and Cross-Site Scripting (XSS) scanner |

---

## Installation

### Requirements

- Python **3.11+**
- Linux (Ubuntu, Debian, Kali, Arch) or **WSL2** (Windows Subsystem for Linux)
- Go **1.21+** (for building third-party Go binaries)

### Recommended Install (`uv tool`)

```bash
uv tool install astrarecon
```

### Alternative Methods

```bash
# Using pipx
pipx install astrarecon

# Using pip
python3.11 -m pip install astrarecon
```

### From Source

```bash
git clone https://github.com/LavSarkari/AstraRecon.git
cd AstraRecon

python3.11 -m venv .venv
source .venv/bin/activate

pip install -e ".[dev]"
```

### Tool Bootstrap & Doctor

After installation, run the diagnostic doctor to inspect or automatically install all missing binaries:

```bash
# Inspect environment and installed tool status
astrarecon doctor

# Automatically install and compile missing tools into ~/.astrarecon/bin/
astrarecon doctor --install-missing
```

---

### Visual DAG Canvas & Web Dashboard

Launch the zero-overhead, real-time visual web interface (< 20MB RAM, optimized for cheap VPSs & cloud instances):

```bash
# Launch dashboard on localhost:8080 and auto-open browser
astrarecon ui

# Bind to 0.0.0.0 on a remote VPS for access over network/reverse proxy
astrarecon ui --host 0.0.0.0 --port 8080 --no-browser
```

Features included in the Web Canvas:
- **Interactive DAG Pipeline**: Visual topological node graph with glowing data paths, live timers, and item yields.
- **Mission Controller**: Launch and abort scans with preset selections (`default`, `fast`, `passive`, `vuln`).
- **Real-Time Log Streamer**: Server-Sent Events (SSE) streaming node stdout/stderr outputs directly to your browser.
- **Findings Explorer**: Searchable, filterable subdomains, live probed endpoints, and Nuclei security findings.
- **Session Archives & AI Export**: One-click download of JSON, CSV, Markdown, or token-budgeted AI distillation bundles.
- **Arsenal Doctor**: Interactive telemetry dashboard displaying the health of all 13 security tool binaries.

### Interactive Recon Console

AstraRecon features a persistent interactive shell with command history, Tab auto-completion, dynamic module context, and centralized options configuration:

```bash
# Launch interactive console
astrarecon console

# Or with short flag
astrarecon -i
```

Inside the interactive shell:

```text
astrarecon (workflow/default) > show options
astrarecon (workflow/default) > set TARGET example.com
astrarecon (workflow/default) > set PROXY http://127.0.0.1:8080
astrarecon (workflow/default) > use workflow/fast
astrarecon (workflow/fast) > run
```

Supported console commands:
- `use <workflow | plugin>` — Select active module context (`workflow/fast`, `plugin/nuclei`, etc.)
- `set <OPTION> <VALUE>` — Configure target, proxy, tools, profile, or scope
- `show options` — Inspect all current parameters and requirements
- `show workflows` / `show plugins` / `show sessions` — View presets, plugins, and scan history
- `run` / `scan` / `exploit` — Execute the active recon workflow
- `sessions -i <id>` — Inspect past scan checkpoints and error logs
- `export ai <id>` — Generate LLM prompt bundle from past session
- `doctor` — Run environment diagnostic check
- `back` — Return to root prompt context

---

### Basic Scanning (CLI)

```bash
# Full 12-stage automated reconnaissance
astrarecon scan example.com

# Start fresh, bypassing any existing session prompts
astrarecon scan example.com --fresh

# Clear previous sessions for this target before scanning
astrarecon scan example.com --clear

# Run a lightweight quick scan
astrarecon scan example.com --workflow fast

# Run passive reconnaissance only
astrarecon scan example.com --workflow passive
```

### Resume & Continuous Recon

```bash
# Resume an interrupted or failed session
astrarecon scan example.com --resume 2026-09-26-001-example-com

# Continuous recon: scan only newly discovered assets since last baseline
astrarecon scan example.com --diff-only
```

### Proxying & Scope Control

```bash
# Route all scanner network traffic through upstream HTTP or SOCKS5 proxy
astrarecon scan example.com --proxy http://127.0.0.1:8080

# Inject custom headers (e.g. authorization or bug bounty verification headers)
astrarecon scan example.com -H "X-Bug-Bounty: hackerone-handle"

# Strict scope enforcement
astrarecon scan example.com --scope-include ".*\.example\.com$" --scope-exclude ".*\.internal\.example\.com$"
```

### Output & File Export

```bash
# Save output to file (format auto-detected by extension: .json, .md, .csv)
astrarecon scan example.com --output results.json
astrarecon scan example.com --output report.md
astrarecon scan example.com --output data.csv

# View summary card only, omitting terminal result tables
astrarecon scan example.com --no-results
```

### Tool Selection & Dynamic Filtering

Easily customize which security tools run during a scan without altering workflow definitions:

```bash
# Include extra tools in your scan (e.g. registered custom tools)
astrarecon scan example.com --with findomain --with dalfox

# Skip specific tools (e.g. omit heavyweight active scanners or slow tools)
astrarecon scan example.com --skip amass --skip gau

# Run only an exact list of tools
astrarecon scan example.com --tools subfinder,dnsx,httpx,nuclei
```

---

## Session Management

AstraRecon stores all session metadata, node checkpoints, logs, and artifacts in `~/.astrarecon/sessions/`.

```bash
# List all recorded sessions with age, status, and progress
astrarecon sessions list

# Inspect detailed checkpoint breakdown and failure logs for a session
astrarecon sessions inspect <session-id>

# Clear all recorded scan sessions and reclaim disk space
astrarecon sessions clear

# Clear sessions for a specific target only
astrarecon sessions clear --target example.com

# Force clear without confirmation prompt
astrarecon sessions clear --force

# Delete a single specific session
astrarecon sessions delete <session-id>

# Prune sessions older than N days or delete failed/interrupted runs
astrarecon sessions prune --days 7
astrarecon sessions prune --failed-only
```

---

## Adding Custom Tools & Plugins

AstraRecon allows you to integrate any CLI security tool in seconds **without writing YAML files or modifying code**.

### Add a New Tool via CLI

Use `astrarecon plugins add <name>` with the `--cmd` flag and smart placeholders (`{target}`, `{output}`, `{hosts}`, `{endpoints}`):

```bash
# Add Findomain for fast subdomain discovery
astrarecon plugins add findomain \
  --stage subdomains \
  --cmd "findomain -t {target} -u {output}" \
  --desc "Fastest subdomain enumerator"

# Add Masscan for ultra-fast port scanning
astrarecon plugins add masscan \
  --stage ports \
  --cmd "masscan -iL {hosts} -p1-65535 --rate 1000 -oG {output}" \
  --desc "High-speed TCP port scanner"

# Add Dalfox for XSS scanning
astrarecon plugins add dalfox \
  --stage vulns \
  --cmd "dalfox file {endpoints} -o {output} --format json" \
  --desc "Parameter analysis and XSS scanner"
```

### Inspect and Remove Custom Tools

```bash
# List all installed plugins (built-in and custom)
astrarecon plugins list

# Inspect the generated YAML manifest
astrarecon plugins show findomain

# Remove a custom tool
astrarecon plugins remove findomain
```

---

## AI Distillation Bundle

Every completed scan automatically distills raw security artifacts into an LLM-optimized prompt bundle located at `~/.astrarecon/sessions/<session-id>/exports/ai/`:

| Artifact | Purpose |
| :--- | :--- |
| `context.json` | Target scope, CIDR ranges, root domains, and environment fingerprint |
| `findings.json` | Triaged vulnerabilities by severity with reproducible `curl` validation commands |
| `js_manifest.json` | Extracted API endpoints, hardcoded tokens, and routes from JavaScript files |
| `prompt.md` | Pre-populated system prompt designed for **GPT-4o**, **Claude 3.5 Sonnet**, and **Gemini 1.5 Pro** without exceeding token budgets |

To re-export or inspect an AI bundle for a past session:

```bash
astrarecon export ai <session-id>
```

---

## Updating AstraRecon

AstraRecon includes a built-in smart updater that detects whether your environment is managed by `uv tool`, `pipx`, or standard `pip`:

```bash
# Update to latest stable release from PyPI
astrarecon update

# Check for updates without installing
astrarecon update --check

# Install latest bleeding-edge commit directly from GitHub main
astrarecon update --source github
```

---

## Contributing & Testing

```bash
# Run the complete test suite (66 unit and integration tests)
uv run --with pytest --with pytest-asyncio pytest tests/

# Build distribution bundle
python -m build

# Validate package distribution
python -m twine check dist/*
```

Pull requests and issues are welcome! For major pipeline changes or new plugins, please open an issue first to discuss the design.

---

## License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for more information.

<p align="center">
  <sub>Built with ❤️ by <a href="https://github.com/LavSarkari">LavSarkari</a> for security engineers who want reconnaissance to behave like a resilient workflow.</sub>
</p>
