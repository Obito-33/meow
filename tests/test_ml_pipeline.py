import tempfile
import unittest
import wave
from pathlib import Path
import numpy as np

from ml.train_classifier import extract_features, load_rows

class AudioFeatureTests(unittest.TestCase):
    def test_extracts_finite_features_from_mono_wav(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "tone.wav"
            rate = 16000
            t = np.arange(rate // 2) / rate
            samples = (0.2 * np.sin(2 * np.pi * 440 * t) * 32767).astype(np.int16)
            with wave.open(str(path), "wb") as wav:
                wav.setnchannels(1)
                wav.setsampwidth(2)
                wav.setframerate(rate)
                wav.writeframes(samples.tobytes())
            features = extract_features(path)
            self.assertEqual(features.shape, (10,))
            self.assertTrue(np.isfinite(features).all())
            self.assertAlmostEqual(features[0], 0.5, places=2)
            self.assertGreater(features[2], 0)

    def test_rejects_empty_audio(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.wav"
            with wave.open(str(path), "wb") as wav:
                wav.setnchannels(1)
                wav.setsampwidth(2)
                wav.setframerate(16000)
            with self.assertRaises(ValueError):
                extract_features(path)

if __name__ == "__main__":
    unittest.main()
