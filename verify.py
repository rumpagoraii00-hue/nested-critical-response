from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tests"))
answer = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "answers/certificate.json"
from check import load, check
result = {"accepted": check(load(answer))}
if not result["accepted"]:
    raise SystemExit("The response formula is incorrect")
print(json.dumps(result, indent=2, default=str))
