"""Train/evaluate a conservative baseline for broad cat vocalization types.

This model is not a cat-language translator and does not infer intent or emotion.
"""
from __future__ import annotations
import argparse
import csv
import json
import math
import struct
import wave
from collections import Counter
from pathlib import Path

import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import balanced_accuracy_score, classification_report
from sklearn.model_selection import GroupShuffleSplit

LABELS = {"meow", "purr", "trill", "hiss_growl", "other"}
FEATURE_NAMES = ["duration_s", "sample_rate_hz", "rms", "peak", "zero_crossing_rate", "mean_abs", "crest_factor", "frame_rms_mean", "frame_rms_std", "frame_zcr_mean"]

def extract_features(path: str | Path) -> np.ndarray:
    path = Path(path)
    with wave.open(str(path), "rb") as wav:
        channels, width, rate, frames = wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()
        if width not in (2, 4):
            raise ValueError(f"{path}: expected 16-bit or 32-bit PCM WAV")
        raw = wav.readframes(frames)
    if not frames or rate <= 0:
        raise ValueError(f"{path}: empty or invalid WAV")
    dtype = np.int16 if width == 2 else np.int32
    samples = np.frombuffer(raw, dtype=dtype).astype(np.float64)
    if channels > 1:
        samples = samples.reshape(-1, channels).mean(axis=1)
    scale = float(2 ** (8 * width - 1))
    x = samples / scale
    rms = float(np.sqrt(np.mean(x * x)))
    peak = float(np.max(np.abs(x)))
    zcr = float(np.mean(np.signbit(x[1:]) != np.signbit(x[:-1]))) if len(x) > 1 else 0.0
    mean_abs = float(np.mean(np.abs(x)))
    crest = peak / max(rms, 1e-9)
    frame_size = max(1, int(rate * 0.05))
    frame_rms, frame_zcr = [], []
    for start in range(0, len(x), frame_size):
        frame = x[start:start + frame_size]
        if not len(frame):
            continue
        frame_rms.append(float(np.sqrt(np.mean(frame * frame))))
        frame_zcr.append(float(np.mean(np.signbit(frame[1:]) != np.signbit(frame[:-1]))) if len(frame) > 1 else 0.0)
    return np.asarray([frames / rate, rate, rms, peak, zcr, mean_abs, crest, float(np.mean(frame_rms)), float(np.std(frame_rms)), float(np.mean(frame_zcr))], dtype=np.float64)

def load_rows(csv_path: Path):
    rows = []
    with csv_path.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            label = (row.get("vocalization_label") or "").strip().lower()
            cat = (row.get("anonymous_cat_id") or "").strip()
            consent = (row.get("consent_status") or "").strip().lower()
            audio = (row.get("audio_path") or "").strip()
            if not label and not audio:
                continue
            if consent != "approved":
                continue
            if label not in LABELS or not cat or not audio:
                raise ValueError("Every approved training row needs anonymous_cat_id, audio_path and a supported vocalization_label")
            path = Path(audio)
            if not path.is_absolute():
                path = csv_path.parent.parent / path
            if not path.is_file():
                raise FileNotFoundError(path)
            rows.append((path, cat, label))
    return rows

def train(csv_path: Path, output: Path):
    rows = load_rows(csv_path)
    cats = {r[1] for r in rows}
    labels = {r[2] for r in rows}
    if len(rows) < 20 or len(cats) < 5 or len(labels) < 2:
        raise ValueError(f"Need at least 20 approved clips from at least 5 different cats and 2 labels; found {len(rows)} clips, {len(cats)} cats, {len(labels)} labels. No model was trained.")
    X = np.vstack([extract_features(r[0]) for r in rows])
    y = np.asarray([r[2] for r in rows])
    groups = np.asarray([r[1] for r in rows])
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=42)
    train_idx, test_idx = next(splitter.split(X, y, groups))
    if len(set(y[train_idx])) < 2 or len(set(y[test_idx])) < 2:
        raise ValueError("The cat-grouped holdout split does not contain at least two labels in both sets. Add balanced samples across cats.")
    model = RandomForestClassifier(n_estimators=300, class_weight="balanced", min_samples_leaf=2, random_state=42)
    model.fit(X[train_idx], y[train_idx])
    predictions = model.predict(X[test_idx])
    metrics = {"balanced_accuracy": float(balanced_accuracy_score(y[test_idx], predictions)), "classification_report": classification_report(y[test_idx], predictions, zero_division=0, output_dict=True), "train_clips": int(len(train_idx)), "test_clips": int(len(test_idx)), "train_cats": int(len(set(groups[train_idx]))), "test_cats": int(len(set(groups[test_idx]))), "labels": sorted(labels), "feature_names": FEATURE_NAMES, "scope": "vocalization type only; not intent, emotion, health or translation"}
    output.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "metrics": metrics, "feature_names": FEATURE_NAMES, "labels": sorted(labels)}, output)
    print(json.dumps(metrics, indent=2))
    print(f"Saved baseline model to {output}")

def predict(audio: Path, model_path: Path):
    bundle = joblib.load(model_path)
    features = extract_features(audio).reshape(1, -1)
    model = bundle["model"]
    probabilities = model.predict_proba(features)[0]
    classes = model.classes_
    order = np.argsort(probabilities)[::-1]
    best = int(order[0])
    confidence = float(probabilities[best])
    result = {"tentative_vocalization_type": str(classes[best]) if confidence >= 0.55 else "unknown", "confidence": confidence, "alternatives": [{"label": str(classes[i]), "score": float(probabilities[i])} for i in order[:3]], "warning": "Not a translation, emotion detector or veterinary assessment."}
    print(json.dumps(result, indent=2))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--output", type=Path, default=Path("model/meow-vocal-type.joblib"))
    parser.add_argument("--predict", type=Path)
    parser.add_argument("--model", type=Path)
    args = parser.parse_args()
    if args.predict:
        if not args.model:
            parser.error("--predict requires --model")
        predict(args.predict, args.model)
    elif args.csv:
        train(args.csv, args.output)
    else:
        parser.error("Provide --csv for training or --predict with --model for inference")

if __name__ == "__main__":
    main()
