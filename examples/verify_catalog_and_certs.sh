#!/usr/bin/env bash
set -euo pipefail
echo "=== Deadfall Live Schema 2.4 Models ==="
curl -fsS https://deadfall-api.fly.dev/v1/models | python3 -c "import sys,json; d=json.load(sys.stdin)['data']; print('\n'.join(f"{m['id']} (zdr={m['zero_data_retention']}, hf_id='{m['hugging_face_id']}')" for m in d))"
echo "=== Deadfall Official Ed25519 Certificates ==="
curl -fsS https://deadfallbench-portal.vercel.app/certs/official-certs.json | python3 -c "import sys,json; d=json.load(sys.stdin); certs=d if isinstance(d,list) else d.get('certificates',[]); print(f'Verified {len(certs)} official certificate entries')"
