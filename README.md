# MovieRecapStudio

Free, CPU-compatible Kokoro narration component for a movie recap editing pipeline.

## Voice engine

- `am_michael`: American male (default).
- `af_heart`: American female.
- Mono, 24 kHz PCM WAV output, with a JSON technical validation report.
- Uses Kokoro ONNX v1.0 int8 and pinned runtime 0.6.0; no paid inference service.

## Test

The [Kokoro smoke test](../../actions/workflows/kokoro-test.yml) checks dependency installation, model checksums and generation of both voices from a short original sample. Download the smoke-test artifact from the completed run. Hosted Actions is for software testing, not mass media rendering. Use an independent local or other permitted compute environment for actual production.

## Local use

Install Python 3.12, espeak-ng, libsndfile and `pip install kokoro-onnx==0.6.0 soundfile`. Download the two model files from [the upstream release](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1) into `models/`: `kokoro-v1.0.int8.onnx` and `voices-v1.0.bin`.

Run `python narrate.py --script script.txt --voice am_michael`. For both voices on the bundled sample, run `python narrate.py --voice both`.

This is the voiceover component only. End-to-end movie analysis, timeline assembly, and chat-to-renderer file transfer have not been integrated. Do not commit private movies or unpublished scripts to this public repo.

Upstream: [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx), [Kokoro](https://github.com/hexgrad/kokoro).
