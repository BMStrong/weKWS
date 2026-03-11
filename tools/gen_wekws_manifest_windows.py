#!/usr/bin/env python3
"""Generate weKWS train/dev/test lists from positive/negative folders on Windows.

Hard-coded for:
D:/2026VitalProject/VoiceAIAssistant/WeKwsTrainingData

Output files:
- D:/2026VitalProject/VoiceAIAssistant/WeKwsTrainingData/data/nihao_xiaotian/train_list.txt
- D:/2026VitalProject/VoiceAIAssistant/WeKwsTrainingData/data/nihao_xiaotian/dev_list.txt
- D:/2026VitalProject/VoiceAIAssistant/WeKwsTrainingData/data/nihao_xiaotian/test_list.txt

Each line format:
<absolute_wav_path> <label>
"""

from __future__ import annotations

import random
from pathlib import Path

ROOT = Path(r"D:/2026VitalProject/VoiceAIAssistant/WeKwsTrainingData")
POS_DIR = ROOT / "wav" / "positive"
NEG_DIR = ROOT / "wav" / "negative"
OUT_DIR = ROOT / "data" / "nihao_xiaotian"

SPLIT_RATIO = (0.8, 0.1, 0.1)  # train, dev, test
SEED = 2026
AUDIO_EXTS = {".wav", ".flac", ".mp3", ".m4a"}


def _list_audio_files(directory: Path) -> list[Path]:
    if not directory.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    files = [p for p in directory.rglob("*") if p.is_file() and p.suffix.lower() in AUDIO_EXTS]
    if not files:
        raise RuntimeError(f"No audio files found in: {directory}")
    return sorted(files)


def _split(items: list[Path], ratios: tuple[float, float, float]) -> tuple[list[Path], list[Path], list[Path]]:
    if abs(sum(ratios) - 1.0) > 1e-9:
        raise ValueError(f"Ratios must sum to 1.0, got {ratios}")

    n = len(items)
    n_train = int(n * ratios[0])
    n_dev = int(n * ratios[1])
    n_test = n - n_train - n_dev

    train = items[:n_train]
    dev = items[n_train : n_train + n_dev]
    test = items[n_train + n_dev : n_train + n_dev + n_test]
    return train, dev, test


def _to_lines(paths: list[Path], label: int) -> list[str]:
    return [f"{p.as_posix()} {label}\n" for p in paths]


def _write_list(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        f.writelines(lines)


def main() -> None:
    random.seed(SEED)

    pos = _list_audio_files(POS_DIR)
    neg = _list_audio_files(NEG_DIR)

    random.shuffle(pos)
    random.shuffle(neg)

    pos_train, pos_dev, pos_test = _split(pos, SPLIT_RATIO)
    neg_train, neg_dev, neg_test = _split(neg, SPLIT_RATIO)

    train_lines = _to_lines(pos_train, 1) + _to_lines(neg_train, 0)
    dev_lines = _to_lines(pos_dev, 1) + _to_lines(neg_dev, 0)
    test_lines = _to_lines(pos_test, 1) + _to_lines(neg_test, 0)

    random.shuffle(train_lines)
    random.shuffle(dev_lines)
    random.shuffle(test_lines)

    train_path = OUT_DIR / "train_list.txt"
    dev_path = OUT_DIR / "dev_list.txt"
    test_path = OUT_DIR / "test_list.txt"

    _write_list(train_path, train_lines)
    _write_list(dev_path, dev_lines)
    _write_list(test_path, test_lines)

    print("Generated list files:")
    print(f"- {train_path}")
    print(f"- {dev_path}")
    print(f"- {test_path}")
    print("Stats:")
    print(f"- positive total: {len(pos)} (train/dev/test={len(pos_train)}/{len(pos_dev)}/{len(pos_test)})")
    print(f"- negative total: {len(neg)} (train/dev/test={len(neg_train)}/{len(neg_dev)}/{len(neg_test)})")


if __name__ == "__main__":
    main()
