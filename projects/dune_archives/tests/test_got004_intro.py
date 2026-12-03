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


class CreatureCompositionTests(unittest.TestCase):
    def test_only_living_creatures_are_selected(self):
        self.assertEqual({spec[0] for spec in intro.CREATURE_SHOTS.values()},
                         {'direwolf', 'mammoth', 'giant'})
        self.assertFalse(hasattr(intro, 'MOCKUP_SHOTS'))

    def test_asset_alpha_and_background_are_preserved(self):
        from PIL import Image
        background = Image.new('RGB', (intro.W, intro.H), (24, 39, 65))
        for shot, spec in intro.CREATURE_SHOTS.items():
            with self.subTest(shot=shot):
                with Image.open(intro.CREATURE_DIR / f'{spec[0]}.png') as source:
                    sprite = source.convert('RGBA')
                self.assertEqual(sprite.getextrema()[3], (0, 255))
                result = intro.composite_creature(background, sprite, spec, .5, shot)
                self.assertEqual(result.size, background.size)
                # Full-screen original background remains visible, no desk/frame.
                self.assertEqual(result.getpixel((0, 0)), (24, 39, 65))
                self.assertEqual(result.getpixel((intro.W-1, intro.H-1)), (24, 39, 65))
                self.assertGreater(np.count_nonzero(np.any(np.asarray(result) != np.asarray(background), axis=2)), 1000)


if __name__ == '__main__':
    unittest.main()
