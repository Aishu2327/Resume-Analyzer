@echo off
rem Runs the app from this folder so the light theme in .streamlit\config.toml is picked up.
cd /d "%~dp0"
call venv\Scripts\activate
streamlit run App.py
