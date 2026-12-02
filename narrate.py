"""Kokoro narration engine. No paid APIs. Run with local model files."""
import argparse
import json
from pathlib import Path
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

SAMPLE = (
    "At first, the town seems perfectly ordinary. But when the lights go out, "
    "a young detective discovers a strange message hidden beneath the floorboards. "
    "What happens next changes everything."
)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--script", type=Path)
    p.add_argument("--voice", choices=["am_michael", "af_heart", "both"], default="am_michael")
    p.add_argument("--model-dir", type=Path, default=Path("models"))
    p.add_argument("--output", type=Path, default=Path("output"))
    p.add_argument("--speed", type=float, default=1.0)
    a = p.parse_args()
    if not 0.8 <= a.speed <= 1.2:
        p.error("speed must be 0.8 to 1.2")
    text = a.script.read_text(encoding="utf-8").strip() if a.script else SAMPLE
    if not text:
        p.error("empty script")
    a.output.mkdir(parents=True, exist_ok=True)
    tts = Kokoro(str(a.model_dir / "kokoro-v1.0.int8.onnx"), str(a.model_dir / "voices-v1.0.bin"))
    report = {}
    for voice in ["am_michael", "af_heart"] if a.voice == "both" else [a.voice]:
        samples, rate = tts.create(text, voice=voice, speed=a.speed, lang="en-us")
        samples = np.asarray(samples, dtype=np.float32)
        if rate != 24000 or not samples.size or not np.isfinite(samples).all() or np.max(np.abs(samples)) < 0.001:
            raise RuntimeError("Invalid or silent audio")
        file = a.output / (voice + ".wav")
        sf.write(file, samples, rate, subtype="PCM_16")
        report[voice] = {"file": file.name, "seconds": len(samples)/rate, "sample_rate": rate, "peak": float(np.max(np.abs(samples)))}
    (a.output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
