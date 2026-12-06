@echo off
python -m venv .venv
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python scripts\train_nlp.py
python scripts\train_vision.py
python -m pytest -q
pause
