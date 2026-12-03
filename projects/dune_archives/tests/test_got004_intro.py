"""Regression: stereo samples must not be duplicated (half-speed narration)."""
import importlib.util
import pathlib
import tempfile
import unittest
import wave

import numpy as np

SPEC = importlib.util.spec_from_file_location('intro', pathlib.Path(__file__).resolve().parents[1] / 'tools/got004_intro.py')
intro = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(intro)


class HookAudioTests(unittest.TestCase):
    def test_stereo_channels_and_speed(self):
        sr = intro.SR
        t = np.arange(sr) / sr
        source = np.stack([.4*np.sin(2*np.pi*440*t), .2*np.sin(2*np.pi*880*t)], axis=1)
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / 'stereo.wav'
            with wave.open(str(path), 'wb') as output:
                output.setparams((2, 2, sr, 0, 'NONE', 'not compressed'))
                output.writeframes((source*32767).astype('<i2').tobytes())
            decoded = intro.decode_wav(path, 2)
        self.assertEqual(decoded.shape, (2*sr, 2))
        np.testing.assert_allclose(decoded[:sr], source, atol=.0001)
        self.assertEqual(float(np.max(np.abs(decoded[sr:]))), 0)
        for ch, hz in enumerate((440, 880)):
            self.assertEqual(np.argmax(abs(np.fft.rfft(decoded[:sr, ch]))), hz)

    def test_mix_is_speech_first_without_clipping(self):
        original = intro.decode_wav(intro.HOOK_AUDIO, intro.HOOK_DUR)
        mix = intro.build_audio()
        self.assertEqual(mix.shape, original.shape)
        self.assertLessEqual(float(abs(mix).max()), .789)
        self.assertGreater(np.corrcoef(original.ravel(), mix.ravel())[0, 1], .999)


class BridgeTests(unittest.TestCase):
    def test_air_cue_is_quiet_and_has_clean_endpoints(self):
        spec = importlib.util.spec_from_file_location('finalizer', pathlib.Path(__file__).resolve().parents[1] / 'tools/got004_finalize.py')
        finalizer = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(finalizer)
        cue = finalizer.bridge_audio()
        self.assertEqual(cue.shape, (43200, 2))
        self.assertLessEqual(float(abs(cue).max()), .01801)
        self.assertEqual(float(abs(cue[[0, -1]]).max()), 0)


class BackgroundOnlyTests(unittest.TestCase):
    def test_all_six_former_overlay_shots_are_unmodified_backgrounds(self):
        from PIL import Image
        from unittest.mock import patch
        # Small frame size keeps this full-sequence regression quick in CI.
        with patch.object(intro, 'W', 320), patch.object(intro, 'H', 180):
            former_overlay_shots = {4, 5, 6, 9, 11, 14}
            count = 0
            for index, frame in enumerate(intro.hook_frames()):
                shot, local = index // intro.FPS + 1, index % intro.FPS
                if shot in former_overlay_shots and local == 12:
                    with Image.open(intro.HOOK_DIR / f'hook_{shot:02d}.jpg') as source:
                        expected = np.asarray(intro.cover(source.convert('RGB'), 320, 180))
                    np.testing.assert_array_equal(frame, expected)
                count += 1
            self.assertEqual(count, 384)
            self.assertEqual(int(frame.max()), 0)  # Retain black transition endpoint.
        self.assertFalse(hasattr(intro, 'CREATURE_SHOTS'))
        self.assertFalse(hasattr(intro, 'MOCKUP_SHOTS'))


if __name__ == '__main__':
    unittest.main()
