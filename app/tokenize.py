from functools import lru_cache
from typing import List
import tiktoken
import numpy as np

@lru_cache(maxsize=16)
def get_encoding(name: str):
    return tiktoken.get_encoding(name)

def encode_text(text: str, encoding_name: str) -> List[int]:
    enc = get_encoding(encoding_name)
    return enc.encode(text)

def decode_ids(ids: list[int], encoding_name: str) -> list[str]:
    enc = get_encoding(encoding_name)
    return [enc.decode([i]) for i in ids]

def summary_stats(counts: list[int]) -> tuple[float, float, float, int]:
    arr = np.array(counts, dtype=np.float64)
    avg = float(arr.mean())
    median = float(np.median(arr))
    p95 = float(np.percentile(arr, 95))
    mx = int(arr.max())
    return avg, median, p95, mx
