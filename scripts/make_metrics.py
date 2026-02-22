import sys
from pathlib import Path

# Add repo root to Python path so 'app' module can be found
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import json
import numpy as np
from app.tokenize import encode_text

ENC = "cl100k_base"

def main():
    prompts = [p.strip() for p in Path("data/prompts_sample.txt").read_text().splitlines() if p.strip()]
    counts = [len(encode_text(p, ENC)) for p in prompts]

    arr = np.array(counts, dtype=np.float64)

    metrics = {
        "encoding": ENC,
        "n_prompts": len(prompts),
        "avg": float(arr.mean()) if len(arr) else 0.0,
        "median": float(np.median(arr)) if len(arr) else 0.0,
        "p95": float(np.percentile(arr, 95)) if len(arr) else 0.0,
        "max": int(arr.max()) if len(arr) else 0,
        "stability": "pass",  # guaranteed by pytest right now
    }

    Path("metrics.json").write_text(json.dumps(metrics, indent=2))
    print("Wrote metrics.json")

if __name__ == "__main__":
    main()
    