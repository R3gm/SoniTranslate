"""Optional local SenseVoice transcription, isolated from fairseq's Hydra version."""

import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from importlib.util import find_spec
from pathlib import Path


SENSEVOICE_MODEL = "FunASR SenseVoiceSmall"


def _transcript(result, language, duration):
    segments = []
    for item in result.get("sentence_info", []):
        text = re.sub(r"<\|[^|]*\|>", "", item["text"]).strip()
        start = max(0, item["start"] / 1000)
        end = min(duration, item["end"] / 1000)
        if text and start < end:
            segments.append({"start": start, "end": end, "text": text})

    if not segments:
        if result.get("text") and "sentence_info" not in result:
            raise ValueError("Missing VAD timestamps. Update FunASR in its environment.")
        raise ValueError("No active speech found in audio")

    if not language:
        tags = re.findall(r"<\|(zh|yue|en|ja|ko)\|>", result.get("text", ""))
        if not tags:
            raise ValueError("SenseVoice could not detect a language. Select it manually.")
        # SoniTranslate uses a single language for alignment and translation.
        votes = Counter("zh" if tag == "yue" else tag for tag in tags)
        language = votes.most_common(1)[0][0]
    return {"segments": segments, "language": language}


def transcribe_sensevoice(audio, language, literalize_numbers, segment_duration_limit):
    if language not in (None, "zh", "zh-TW", "en", "ja", "ko"):
        raise ValueError(
            "SenseVoice supports Chinese, English, Japanese and Korean. "
            "Use automatic detection for Cantonese or select Whisper for other languages."
        )

    if len(audio) == 0:
        raise ValueError("No active speech found in audio")

    python = os.environ.get("SONITR_FUNASR_PYTHON")
    if not python and not find_spec("funasr"):
        raise RuntimeError(
            "Set SONITR_FUNASR_PYTHON to the Python executable in your FunASR "
            "environment before starting SoniTranslate. See the SenseVoice setup in the README."
        )

    # Reuse WhisperX's mono 16 kHz samples, including when vocals were isolated.
    # File-backed input avoids duplicating a whole video in a subprocess pipe.
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        audio.tofile(path / "audio.f32")
        subprocess.run(
            [
                python or sys.executable, "-I", str(Path(__file__).resolve()), tmp,
                "zh" if language == "zh-TW" else language or "auto",
                str(int(segment_duration_limit * 1000)),
                "0" if literalize_numbers else "1",
            ],
            check=True,
        )
        result = json.loads((path / "result.json").read_text(encoding="utf-8"))
    return _transcript(result, language, len(audio) / 16000)


def _run(tmp, language, limit_ms, use_itn):
    import numpy as np
    from funasr import AutoModel

    path = Path(tmp)
    model = AutoModel(
        model="iic/SenseVoiceSmall",
        vad_model="fsmn-vad",
        vad_kwargs={"max_single_segment_time": int(limit_ms)},
        device=os.environ.get("SONITR_DEVICE", "cpu"),
        disable_update=True,
        trust_remote_code=False,
    )
    result = model.generate(
        input=np.memmap(path / "audio.f32", dtype="float32", mode="c"),
        language=language,
        use_itn=use_itn == "1",
        sentence_timestamp="vad",
    )
    (path / "result.json").write_text(
        json.dumps(result[0] if result else {}), encoding="utf-8"
    )


if __name__ == "__main__":
    _run(*sys.argv[1:])
