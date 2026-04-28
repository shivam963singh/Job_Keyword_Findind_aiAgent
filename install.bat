@echo off
python -m venv .venv
call .venv\Scripts\activate.bat
pip install -r requirements.txt
python -m spacy download en_core_web_sm
