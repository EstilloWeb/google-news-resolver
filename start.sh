#!/usr/bin/env bash
# Instala navegadores do Playwright
playwright install
# Inicializa FastAPI com uvicorn usando a porta fornecida pelo Render
uvicorn main:app --host 0.0.0.0 --port $PORT