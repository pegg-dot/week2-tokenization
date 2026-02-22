from pydantic import BaseModel
from typing import Literal, Optional

EncodingName = Literal["cl100k_base", "p50k_base", "r50k_base"]

class TokenizeRequest(BaseModel):
    text: str
    encoding: EncodingName = "cl100k_base"
    return_tokens: bool = True

class TokenizeResponse(BaseModel):
    encoding: str
    count: int
    ids: list[int]
    tokens: Optional[list[str]] = None

class BudgetReportRequest(BaseModel):
    prompts: list[str]
    encoding: EncodingName = "cl100k_base"
    budget: Optional[int] = None

class BudgetRow(BaseModel):
    prompt: str
    count: int
    over_budget: Optional[bool] = None

class BudgetReportResponse(BaseModel):
    encoding: str
    avg: float
    median: float
    p95: float
    max: int
    rows: list[BudgetRow]
