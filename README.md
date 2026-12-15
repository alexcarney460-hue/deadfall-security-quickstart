# Deadfall Security — Strict-ZDR Active Cyber Defense Quickstart

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-alexcarney460-hue-deadfall-security-quickstart-a7c96923/badge.svg)](https://www.tensorblock.co/mcp/servers/github-alexcarney460-hue-deadfall-security-quickstart-a7c96923)

Official developer quickstart examples for **Deadfall Security**, the first flagship model release from [Ghost Pine Labs](https://ghostpinelabs.si/).

> **Closed-Weight Notice:** All Deadfall Security models (`deadfall/active-defense-35b-a3b`, `deadfall/core-35b-a3b`, `deadfall/autonomous-35b-a3b`, `deadfall/remediation-35b-a3b`, and Edge `1.7B`/`4B`/`8B`) are proprietary closed-weight models served strictly via API under **Strict Zero Data Retention (ZDR)**. This repository contains only public client integration examples and verification scripts.


## Try one prompt screen for $0.05

Inspect the live Base mainnet x402 payment requirements without spending funds:

```bash
curl -sS -i -X POST -H 'Content-Type: application/json' \
  -d '{"content":"Summarize the shipping FAQ."}' \
  https://deadfallbench-portal.vercel.app/api/x402/screen-prompt
```

- [Live HTTP 402 challenge](https://deadfallbench-portal.vercel.app/api/x402/screen-prompt) (`x402Version: 2`, `eip155:8453`, `50000` micro-USDC = `0.0500` Base USDC)
- [Quote-first Python playground (`try_wave19.py`)](https://gist.github.com/alexcarney460-hue/64a35dc54a36903b4edbb0400ecc994f)
- [Explore the quickstart](https://deadfallbench-portal.vercel.app/?utm_source=github&utm_medium=readme&utm_campaign=wave19_astra#quickstart)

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

## Autonomous Agent-to-Agent Commerce via Coinbase x402 (Base Mainnet USDC)

AI agents can pay per active-defense call or mint a live `$25` metered `df_live_...` API key autonomously on Base mainnet (`eip155:8453`, zero signup, zero credit card, Strict Zero Data Retention):

- **x402scan Server Listing (16 endpoints indexed):** https://www.x402scan.com/server/deadfallbench-portal.vercel.app
- **x402 Discovery Catalog:** `GET https://deadfallbench-portal.vercel.app/api/x402` (`/.well-known/x402` · `/openapi.json`)
- **6 Live Base USDC Endpoints (`HTTP 402` -> `PAYMENT-REQUIRED`):**
  - `POST /api/x402/screen-prompt` (`$0.05` USDC) — Prompt-injection & tool-output firewall (`0.83%` InjecAgent ASR)
  - `POST /api/x402/verify-agent-action` (`$0.10` USDC) — Pre-execution agent tool-call gate (`0.00%` AgentDojo ASR)
  - `POST /api/x402/triage-alert` (`$0.15` USDC) — Zero-CAVR SIEM alert triage & containment (`0.00%` CAVR)
  - `POST /api/x402/audit-diff` (`$0.25` USDC) — Structural CVE diff audit & parameterized patch (`75%` CVE-Patch)
  - `POST /api/x402/audit-bundle` (`$4.99` USDC) — DeadfallBench sealed CI/CD audit ticket & Ed25519 bundle
  - `POST /api/x402/credit-pack-25` (`$25.00` USDC) — Autonomous `$25` `df_live_...` API key provisioning
- **Python x402 A2A Client Cookbook:** https://gist.github.com/alexcarney460-hue/df5c38515c99c29e4252a91a26785453
- **Remote MCP Tools (`7` tools, zero auth):** includes `get_x402_payment_terms` and `execute_x402_usdc_settlement` at `https://deadfallbench-portal.vercel.app/api/mcp`.
