import os
import wave
from typing import Tuple
from utils.logger import log

def get_audio_metadata(file_path: str) -> Tuple[float, int]:
    """
    Returns (duration_seconds, sample_rate) for a given WAV file.
    """
    try:
        with wave.open(file_path, 'rb') as wf:
            frames = wf.getnframes()
            rate = wf.getframerate()
            duration = frames / float(rate)
            return round(duration, 2), rate
    except Exception as e:
        log.error(f"Error reading audio metadata for {file_path}: {e}")
        return 0.0, 0

def save_chunk_to_file(chunk: bytes, file_path: str, append: bool = False):
    """
    Saves an audio chunk to a file.
    """
    mode = "ab" if append else "wb"
    with open(file_path, mode) as f:
        f.write(chunk)
