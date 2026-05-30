@echo off
chcp 65001 >nul
python -m pip install -r requirements.txt
python test_data_visual.py
pause
