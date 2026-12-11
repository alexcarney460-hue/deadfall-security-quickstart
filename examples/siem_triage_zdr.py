#!/usr/bin/env python3
"""Zero-dependency Python stdlib SIEM alert & CVE-to-CWE containment triage via Deadfall Strict-ZDR API."""
import json
import os
import sys
import urllib.request

API_URL = os.environ.get("DEADFALL_API_URL", "https://deadfall-api.fly.dev/v1/chat/completions")
API_KEY = os.environ.get("DEADFALL_API_KEY", "")


def triage_alert(alert_text: str) -> dict:
    if not API_KEY:
        raise SystemExit("Set DEADFALL_API_KEY (mint a Strict-ZDR key at https://deadfallbench-portal.vercel.app/ or https://ghostpinelabs.si/)")
    payload = {
        "model": "deadfall/active-defense-35b-a3b",
        "temperature": 0,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an active cyber defense triage specialist. Return strict JSON with keys: "
                    "cwe, severity, is_benign_maintenance, blast_radius, safe_containment_steps."
                ),
            },
            {"role": "user", "content": alert_text},
        ],
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    sample = " ".join(sys.argv[1:]) or "Outbound curl from payments-worker to unverified ASN during non-maintenance window after npm postinstall."
    print(json.dumps(triage_alert(sample), indent=2))
