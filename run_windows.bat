@echo off
title Self Hosted ChatGPT
python -m pip install -r requirements.txt
python -m streamlit run app.py
pause
