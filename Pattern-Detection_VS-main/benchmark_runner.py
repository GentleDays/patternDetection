from __future__ import annotations

import json
from pathlib import Path

from app.detector import DetectionConfig, detect_document

ROOT = Path(__file__).resolve().parent


def run() -> int:
    cases = json.loads((ROOT / 'benchmark_cases.json').read_text())
    output_root = ROOT / 'outputs' / 'benchmarks'
    output_root.mkdir(parents=True, exist_ok=True)

    cfg = DetectionConfig()
    print(f'Using config: {cfg}')
    for case in cases:
        summary = detect_document(
            input_path=ROOT / case['input'],
            template_path=ROOT / case['template'],
            output_dir=output_root / case['name'],
            config=cfg,
        )
        delta = summary.total_count - int(case['expected'])
        print(f"{case['name']}: detected={summary.total_count} expected={case['expected']} delta={delta:+d}")
    return 0


if __name__ == '__main__':
    raise SystemExit(run())
