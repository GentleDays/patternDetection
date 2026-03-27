# Worklog

## 2026-03-24

- Scheduler path re-attempted after gateway fix.
- Preparing recurring 2-hour Discord progress reports for pattern-detection work.
- Next engineering step: modify `app/detector.py` to improve combined color + geometry discrimination and dense-candidate deduplication.
- Received first real benchmark assets from TalitarC: input drawing image + brown-circle markup crop.
- Received second benchmark pair: another input drawing + line-pattern markup crop.
- Added benchmark metadata and a simple `benchmark_runner.py` for the two user-provided cases.
- Modified detector post-processing to add patch verification scoring (mask/edge/aspect/fill) after NMS.
- Relaxed center-distance duplicate suppression to reduce undercounting in dense repeated patterns.
- Python environment fixed enough to run the benchmark harness locally.
- Found and patched a detector refactor bug: `_nms_groups()` call site missing the new `center_suppression_factor` argument.
- Received more benchmark/training samples from TalitarC covering multiple markup types and counts on two training images.
- User provided explicit filename-to-target mapping for training1/training2 plus brown/blue/green/black circle templates.
