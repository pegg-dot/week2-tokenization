import streamlit as st
import requests

API_URL = "http://127.0.0.1:8001"

st.set_page_config(page_title="Tokenizer Explorer", page_icon="🧩", layout="wide")

# --- Airbnb-ish styling (soft cards, clean type, chip pills) ---
st.markdown(
    """
    <style>
      .block-container { max-width: 1100px; padding-top: 2.2rem; padding-bottom: 2.2rem; }
      h1, h2, h3 { letter-spacing: -0.02em; }

      .card {
        background: rgba(255,255,255,0.85);
        border: 1px solid rgba(0,0,0,0.08);
        border-radius: 18px;
        padding: 18px 18px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.06);
      }
      .subtle { color: rgba(0,0,0,0.55); font-size: 0.95rem; }

      .chipwrap { display:flex; flex-wrap:wrap; gap:8px; margin-top: 10px; }
      .chip {
        padding: 7px 10px;
        border-radius: 999px;
        border: 1px solid rgba(0,0,0,0.10);
        background: rgba(0,0,0,0.03);
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
        font-size: 12px;
        line-height: 1;
        max-width: 260px;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
      .chip:hover { border-color: rgba(0,0,0,0.18); background: rgba(0,0,0,0.04); }

      .kpi {
        display:flex;
        gap:14px;
        margin-top: 12px;
      }
      .kpiBox{
        flex:1;
        border: 1px solid rgba(0,0,0,0.08);
        border-radius: 16px;
        padding: 14px 14px;
        background: rgba(255,255,255,0.60);
      }
      .kpiLabel{ font-size: 0.85rem; color: rgba(0,0,0,0.55); }
      .kpiValue{ font-size: 1.35rem; font-weight: 650; margin-top: 4px; }
      .kpiSmall{ font-size: 0.9rem; color: rgba(0,0,0,0.65); margin-top: 2px; }

      /* Make inputs softer */
      textarea, input { border-radius: 14px !important; }
      div[data-baseweb="select"] > div { border-radius: 14px !important; }

      /* Buttons */
      .stButton button { border-radius: 14px; padding: 0.55rem 0.8rem; font-weight: 600; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("## Tokenizer Explorer")
st.markdown('<div class="subtle">Paste text → see token count, token text chips, and a token budget report.</div>', unsafe_allow_html=True)

tab1, tab2 = st.tabs(["Tokenize", "Budget report"])

# --------------------- TAB 1: TOKENIZE ---------------------
with tab1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    left, right = st.columns([2, 1])

    with left:
        text = st.text_area("Text", value=" New York 😂", height=170)

    with right:
        encoding = st.selectbox("Encoding", ["cl100k_base", "p50k_base", "r50k_base"], index=0)
        return_tokens = st.checkbox("Return token text", value=True)
        go = st.button("Tokenize", use_container_width=True)

    if go:
        try:
            r = requests.post(
                f"{API_URL}/tokenize",
                json={"text": text, "encoding": encoding, "return_tokens": return_tokens},
                timeout=10,
            )
            r.raise_for_status()
            st.session_state["tokenize_result"] = r.json()
        except Exception as e:
            st.error(f"API error: {e}")

    data = st.session_state.get("tokenize_result")

    if data:
        # KPIs
        st.markdown(
            f"""
            <div class="kpi">
              <div class="kpiBox">
                <div class="kpiLabel">Token count</div>
                <div class="kpiValue">{data["count"]}</div>
              </div>
              <div class="kpiBox">
                <div class="kpiLabel">Encoding</div>
                <div class="kpiValue">{data["encoding"]}</div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Chips
        st.markdown("#### Tokens")
        tokens = data.get("tokens")
        ids = data.get("ids", [])

        if tokens:
            # Escape token text for HTML display
            def esc(s: str) -> str:
                return (
                    s.replace("&", "&amp;")
                     .replace("<", "&lt;")
                     .replace(">", "&gt;")
                     .replace('"', "&quot;")
                )

            chips = []
            for i, tok in enumerate(tokens):
                tid = ids[i] if i < len(ids) else None
                label = esc(tok).replace(" ", "␠")  # visualize spaces
                chips.append(f'<span class="chip" title="id: {tid}">{label}</span>')
            chips_html = '<div class="chipwrap">' + "".join(chips) + "</div>"
            st.markdown(chips_html, unsafe_allow_html=True)
            st.caption("Tip: hover a chip to see its token ID. Spaces are shown as ␠.")
        else:
            # fallback
            chips_html = '<div class="chipwrap">' + "".join([f'<span class="chip">{i}</span>' for i in ids]) + "</div>"
            st.markdown(chips_html, unsafe_allow_html=True)

        st.markdown("#### Raw")
        st.write("IDs")
        st.code(ids)
        if tokens:
            st.write("Token text")
            st.code(tokens)

        # Quick note about the emoji split issue you saw (replacement chars)
        if tokens and any(t == " �" or t == "�" for t in tokens):
            st.info(
                "You're seeing replacement characters (�). That's a known artifact when decoding some single-token bytes in isolation. "
                "We can improve display by decoding contiguous spans instead of token-by-token if you want."
            )
    else:
        st.markdown('<div class="subtle" style="margin-top:10px;">Click <b>Tokenize</b> to call the API.</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# --------------------- TAB 2: BUDGET REPORT ---------------------
with tab2:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### Token budget report")
    st.markdown('<div class="subtle">One prompt per line → counts + avg/median/p95/max.</div>', unsafe_allow_html=True)

    colA, colB = st.columns([2, 1])

    with colA:
        prompts_text = st.text_area(
            "Prompts (one per line)",
            value="hi\nTell me a long story about rowing in Italy 😂😂😂\nhttps://example.com/a?b=c&d=e",
            height=170,
        )

    with colB:
        encoding2 = st.selectbox("Encoding", ["cl100k_base", "p50k_base", "r50k_base"], index=0, key="enc2")
        use_budget = st.checkbox("Flag over-budget", value=True)
        budget = st.number_input("Budget", min_value=1, value=50, step=10, disabled=not use_budget)
        run_report = st.button("Run report", use_container_width=True)

    if run_report:
        prompts = [p.strip() for p in prompts_text.splitlines() if p.strip()]
        payload = {"prompts": prompts, "encoding": encoding2}
        if use_budget:
            payload["budget"] = int(budget)

        try:
            r = requests.post(f"{API_URL}/budget_report", json=payload, timeout=15)
            r.raise_for_status()
            st.session_state["budget_result"] = r.json()
        except Exception as e:
            st.error(f"API error: {e}")

    rep = st.session_state.get("budget_result")

    if rep:
        st.markdown("#### Summary")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Avg", f'{rep["avg"]:.2f}')
        c2.metric("Median", f'{rep["median"]:.2f}')
        c3.metric("P95", f'{rep["p95"]:.2f}')
        c4.metric("Max", rep["max"])

        st.markdown("#### Rows")
        st.dataframe(rep["rows"], use_container_width=True)

    else:
        st.markdown('<div class="subtle" style="margin-top:10px;">Click <b>Run report</b> to call the API.</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
