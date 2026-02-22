from app.tokenize import encode_text

ENC = "cl100k_base"

def test_budget_system_prompt_under_limit():
    system_prompt = "You are a helpful assistant."
    budget = 50
    assert len(encode_text(system_prompt, ENC)) <= budget