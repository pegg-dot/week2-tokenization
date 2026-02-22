#!/usr/bin/env bash
set -e
source .venv/bin/activate
streamlit run ui/app.py --server.port 8502
