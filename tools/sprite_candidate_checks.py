"""Small read-only PNG/hash/atlas checks shared by explicit art checkers.

No file writes, exports, game execution or visual approval. Geometry only.
"""
import hashlib
from PIL import Image


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_hashed_images(root, items):
    for item in items:
        path = root / item['path']
        assert sha(path) == item['sha256'], path
        assert list(Image.open(path).size) == item['size'], path


def check_atlas_frames(sheet, records, cell, support):
    width, height = cell
    assert sheet.size == (width * len(records), height)
    assert sheet.getchannel('A').getextrema() == (0, 255)
    frames = []
    for index, record in enumerate(records):
        frame = sheet.crop((index * width, 0, (index + 1) * width, height))
        box = frame.getchannel('A').getbbox()
        assert box and list(box) == record['occupiedBox']
        assert box[0] > 0 and box[1] > 0 and box[2] < width and box[3] == support
        assert hashlib.sha256(frame.tobytes()).hexdigest() == record['rgbaSha256']
        assert record['destination'][1] + record['resizedFigure'][1] == support
        frames.append(frame.tobytes())
    assert len(set(frames)) == len(records)
    return frames
