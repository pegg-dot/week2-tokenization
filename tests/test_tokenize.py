import json
from pathlib import Path
from app.tokenize import encode_text

ENC = "cl100k_base"

def load_weird():
    return json.loads(Path("data/weird_splits.json").read_text())

def test_stability_same_text_same_ids():
    for text in load_weird():
        a = encode_text(text, ENC)
        b = encode_text(text, ENC)
        assert a == b

def test_non_empty_text_has_tokens():
    assert len(encode_text("hello", ENC)) >= 1

def test_leading_space_changes_tokens_for_some_cases():
    a = encode_text(" New York", ENC)
    b = encode_text("New York", ENC)
    assert a != b
