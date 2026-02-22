from fastapi import FastAPI
from app.schemas import (
    TokenizeRequest, TokenizeResponse,
    BudgetReportRequest, BudgetReportResponse, BudgetRow
)
from app.tokenize import encode_text, decode_ids, summary_stats

app = FastAPI(title="Week 2 — Tokenization")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/tokenize", response_model=TokenizeResponse)
def tokenize(req: TokenizeRequest):
    ids = encode_text(req.text, req.encoding)
    tokens = decode_ids(ids, req.encoding) if req.return_tokens else None
    return TokenizeResponse(
        encoding=req.encoding,
        count=len(ids),
        ids=ids,
        tokens=tokens
    )

@app.post("/budget_report", response_model=BudgetReportResponse)
def budget_report(req: BudgetReportRequest):
    counts = []
    rows = []

    for p in req.prompts:
        c = len(encode_text(p, req.encoding))
        counts.append(c)
        rows.append(
            BudgetRow(
                prompt=p,
                count=c,
                over_budget=(c > req.budget) if req.budget is not None else None
            )
        )

    avg, median, p95, mx = summary_stats(counts)
    return BudgetReportResponse(
        encoding=req.encoding,
        avg=avg,
        median=median,
        p95=p95,
        max=mx,
        rows=rows
    )