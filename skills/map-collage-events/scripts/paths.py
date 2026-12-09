"""Satu-satunya tempat path aset. Semua bisa diganti lewat environment variable."""
import os

WORK = os.environ.get('MC_WORK', os.getcwd())
FONTS = os.path.join(WORK, 'fonts') + os.sep
BASE = os.environ.get('MC_BASE', os.path.join(WORK, 'img', 'base4k.png'))
PAINT = os.environ.get('MC_PAINT', os.path.join(WORK, 'img', 'delacroix.jpg'))
LABELS = os.environ.get('MC_LABELS', os.path.join(WORK, 'img', 'label_boxes.json'))
FAMILIES = os.environ.get('MC_FAMILIES', os.path.join(WORK, 'keluarga', 'peta-keluarga.json'))
OUT = os.environ.get('MC_OUT', os.path.join(WORK, 'out'))


def out(*parts):
    return os.path.join(OUT, *parts)
