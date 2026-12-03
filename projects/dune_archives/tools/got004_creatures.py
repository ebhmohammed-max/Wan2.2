#!/usr/bin/env python3
"""Key AI-generated creature plates into reusable alpha assets; never draw creatures.

Source plates are isolated on uniform chroma green. Edge spill is removed and
transparent margins trimmed. Run once after generation; retain sources + cutouts.
"""
from pathlib import Path
import numpy as np
from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / '19_batches/GOT004/hook_creatures'
NAMES = ('direwolf', 'mammoth', 'giant')


def key_plate(image):
    rgb = np.asarray(image.convert('RGB')).astype(np.float32)
    r, g, b = rgb.transpose(2, 0, 1)
    excess = g - np.maximum(r, b)
    # A soft boundary retains fur detail; all strong green is fully transparent.
    alpha = 1 - np.clip((excess - 12) / 68, 0, 1)
    alpha = alpha * alpha * (3 - 2 * alpha)
    # Spill suppression acts only on green-biased pixels, not normal fur colours.
    rgb[:, :, 1] = np.minimum(g, np.maximum(r, b) + 6)
    rgba = np.dstack((np.clip(rgb, 0, 255), alpha * 255)).astype(np.uint8)
    result = Image.fromarray(rgba)
    box = result.getchannel('A').getbbox()
    if box is None:
        raise ValueError('Empty matte')
    return result.crop(box)


if __name__ == '__main__':
    for name in NAMES:
        source = ASSETS / f'{name}_source.png'
        with Image.open(source) as image:
            asset = key_plate(image)
        path = ASSETS / f'{name}.png'
        asset.save(path)
        print(path.name, asset.size, 'alpha', asset.getextrema()[3])
