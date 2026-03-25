# Pattern Detection Progress Log

## 2026-03-23

- Cron-based progress reporting requested for every 2 hours.
- Initial repo discovery completed.
- Main detector identified in `app/detector.py`.
- Current known benchmark from user: brown-circle-like markup expected count = 86 on provided example image.
- User clarified detection must consider both color and geometry, not color alone.
- Pending from user: real input file(s) and markup template crops.

### Immediate engineering goals

1. Improve robustness of combined color + geometry scoring.
2. Reduce duplicate detections in dense drawings.
3. Make thresholds more adaptive to pattern type and scale.
4. Add a simple evaluation/tuning path for known expected counts.

### Current status

- Real benchmark inputs received from TalitarC:
  - brown-circle case expected = 86
  - line-pattern case expected ≈ 81
- First detector improvement pass landed:
  - patch-level verification scoring added after NMS
  - center-distance duplicate suppression relaxed for dense symbols
  - benchmark cases recorded in `benchmark_cases.json`
  - quick benchmark runner added in `benchmark_runner.py`
- Immediate blocker: Python runtime on this host currently lacks a working pip/opencv setup, so benchmark execution is not yet available.
