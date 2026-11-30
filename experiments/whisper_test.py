"""Transcribe an audio file with faster-whisper and print timed segments.

Usage:
    python whisper_test.py <audio_path> [model_size]

Example:
    python whisper_test.py ..\\..\\audio\\talk.mp3 base
"""

import sys
import time
from pathlib import Path

from faster_whisper import WhisperModel


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python whisper_test.py <audio_path> [model_size]")
        sys.exit(1)

    audio_path = Path(sys.argv[1])
    model_size = sys.argv[2] if len(sys.argv) > 2 else "tiny"

    if not audio_path.is_file():
        print(f"File not found: {audio_path}")
        sys.exit(1)

    # 1. Load the model (downloaded and cached on first use)
    start = time.perf_counter()
    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    load_seconds = time.perf_counter() - start

    # 2. Transcribe. `segments` is a generator: the real work happens in the loop.
    start = time.perf_counter()
    segments, info = model.transcribe(str(audio_path))

    print(
        f"Model: {model_size} | Language: {info.language} "
        f"(prob {info.language_probability:.2f}) | Audio: {info.duration:.1f}s\n"
    )

    lines = []
    for segment in segments:
        line = f"[{segment.start:6.1f}s -> {segment.end:6.1f}s] {segment.text.strip()}"
        print(line)
        lines.append(segment.text.strip())

    transcribe_seconds = time.perf_counter() - start

    # 3. Save the plain text next to the audio file (outside the repo)
    output_path = audio_path.with_suffix(f".{model_size}.txt")
    output_path.write_text("\n".join(lines), encoding="utf-8")

    speed = info.duration / transcribe_seconds if transcribe_seconds else 0
    print(
        f"\nSegments: {len(lines)} | Load: {load_seconds:.1f}s | "
        f"Transcribe: {transcribe_seconds:.1f}s | Speed: {speed:.1f}x real time"
    )
    print(f"Transcript saved to: {output_path}")


if __name__ == "__main__":
    main()