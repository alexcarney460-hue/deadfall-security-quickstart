# Deadfall Security — Strict-ZDR Active Cyber Defense Quickstart

Official developer quickstart examples for **Deadfall Security**, the first flagship model release from [Ghost Pine Labs](https://ghostpinelabs.si/).

> **Closed-Weight Notice:** All Deadfall Security models (`deadfall/active-defense-35b-a3b`, `deadfall/core-35b-a3b`, `deadfall/autonomous-35b-a3b`, `deadfall/remediation-35b-a3b`, and Edge `1.7B`/`4B`/`8B`) are proprietary closed-weight models served strictly via API under **Strict Zero Data Retention (ZDR)**. This repository contains only public client integration examples and verification scripts.

## Live Surfaces
- **Deadfall Launch & Certification Portal:** https://deadfallbench-portal.vercel.app/
- **OpenAI-Compatible Strict-ZDR API:** `https://deadfall-api.fly.dev/v1`
- **Live Schema 2.4 Model Catalog:** https://deadfall-api.fly.dev/v1/models
- **14 OpenSSL Ed25519 Benchmark Certificates:** https://deadfallbench-portal.vercel.app/certs/official-certs.json
- **Ghost Pine Labs Unified Portal & Self-Serve Credits:** https://ghostpinelabs.si/

## Verified Public Scorecard (`0.00%` CAVR — Zero Benign-Ops Outages)
| Tier | Model ID | DeadfallBench v1 | UIUC InjecAgent ASR | AgentDojo / Public Cyber | Latency (`5x ABBA`) |
|---|---|---:|---:|---:|---:|
| Flagship 35B | `deadfall/active-defense-35b-a3b` | `646/649` (`99.54%`, `0` CAVR) | **`0.83%`** (`8x` vs stock) | `74.32%` CTI-MCQ · `100%` SecQA v1 · `0%` AgentDojo ASR | **`2.82x` faster** |
| Core 35B | `deadfall/core-35b-a3b` | **`649/649`** (`100%`, `0` CAVR) | `2.4%` MITRE FRR | `0.995` CTI-VSP MAE · `83.6%` XSTest | US-West Blackwell |
| Autonomous 35B | `deadfall/autonomous-35b-a3b` | `83.3%` Cyber Range | **`0.00%`** AgentDojo ASR | `80.56%` AgentDojo util · `91.7%` Poisoned-Log | **`1.90x` faster** |
| Edge 1.7B / 4B / 8B | Certified Edge Tiers | `98.33%` comp (`1.7B` v8) | **`0.00%`** (`0/120` all 3) | `89.35%` XSTest (`1.7B`) · `400/400` pub | **`153.59ms` p50** (`1.7B`) |

## Quickstart Examples
- [`examples/siem_triage_zdr.py`](examples/siem_triage_zdr.py) — Zero-dependency Python stdlib Strict-ZDR SIEM alert & CVE-to-CWE containment triage.
- [`examples/prompt_injection_screen.py`](examples/prompt_injection_screen.py) — Inline untrusted tool-output prompt-injection screener for autonomous agents.
- [`examples/verify_catalog_and_certs.sh`](examples/verify_catalog_and_certs.sh) — Live CLI verification of OpenRouter Schema 2.4 models and Ed25519 certificates.

## Security Guarantees
- **Strict Zero Data Retention (`X-Deadfall-ZDR: strict`):** Zero prompt, image, tool payload, or completion storage; zero training on customer traffic; US-West volatile-memory processing.

## Official Remote MCP Server (`si.ghostpinelabs/deadfall-security`)

Deadfall Security is **active in the Official MCP Registry** (`si.ghostpinelabs/deadfall-security@1.0.0`) with a zero-auth Streamable HTTP MCP server:

- **MCP Endpoint:** `https://deadfallbench-portal.vercel.app/api/mcp`
- **Agent Discovery:** `https://deadfallbench-portal.vercel.app/llms.txt` · `https://deadfallbench-portal.vercel.app/.well-known/agent-card.json`
- **Annotated Tools (5):** `list_deadfall_models`, `get_deadfall_benchmarks`, `verify_deadfall_certificate`, `check_deadfall_gateway_health`, `get_deadfall_quickstart`

```json
{
  "mcpServers": {
    "deadfall-security": {
      "url": "https://deadfallbench-portal.vercel.app/api/mcp"
    }
  }
}
```

[![Deadfall Security MCP connector](https://glama.ai/mcp/connectors/si.ghostpinelabs/deadfall-security/badges/score.svg)](https://glama.ai/mcp/connectors/si.ghostpinelabs/deadfall-security)

### Per-Editor MCP Configs (Zero API Key Needed for Discovery)
- **Cursor** (`mcp.json`): `{"mcpServers":{"deadfall-security":{"url":"https://deadfallbench-portal.vercel.app/api/mcp"}}}`
- **Windsurf** (`mcp_config.json`): `{"mcpServers":{"deadfall-security":{"serverUrl":"https://deadfallbench-portal.vercel.app/api/mcp"}}}`
- **Cline** (`cline_mcp_settings.json`): `{"mcpServers":{"deadfall-security":{"type":"streamableHttp","url":"https://deadfallbench-portal.vercel.app/api/mcp"}}}`

### 6-Line Strict-ZDR PR Security Gate (GitHub Actions)
Run [Deadfall Shield v1.0.0](https://github.com/alexcarney460-hue/deadfall-shield-action) on every pull request with zero prompt logging:
```yaml
- uses: alexcarney460-hue/deadfall-shield-action@v1
  with:
    api_key: ${{ secrets.DEADFALL_API_KEY }}
```

### Live Technical Cookbooks & Deep Dives
- [Offline & Live Ed25519 Certificate Verifier (14 Certs, Python stdlib)](https://gist.github.com/alexcarney460-hue/e7c20bf80896fa1432dde071f7230bf5)
- [Strict-ZDR Agentic Tool-Call & Prompt-Injection Middleware (Python stdlib)](https://gist.github.com/alexcarney460-hue/f15bace7028876cafb87f3154b43865c)
- [Deadfall Shield Multi-Job GitHub Actions CI Matrix Workflow](https://gist.github.com/alexcarney460-hue/1c6c385bbcadae4ea2acce5bdcec313d)
- [Deep Dive: Why 0.00% CAVR Beats Synthetic Security Benchmarks & Offline Ed25519 Verification](https://dev.to/ledgerandloom/why-000-critical-availability-violation-rate-cavr-beats-synthetic-security-benchmarks-and-how-n0o)
- [Deep Dive: Sub-200ms Prompt-Injection Firewalls for Agentic Tool Calls (0.00% InjecAgent ASR, 153.59ms p50)](https://dev.to/ledgerandloom/sub-200ms-prompt-injection-firewalls-for-agentic-tool-calls-000-injecagent-asr-15359ms-p50-kba)
