#!/bin/bash
cd /c/Users/acer/supoclip/backend && uv run uvicorn src.main:app --host 0.0.0.0 --port 8000
