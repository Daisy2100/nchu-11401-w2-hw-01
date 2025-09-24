@echo off
echo 正在啟動互動式線性迴歸應用程式...
echo.
echo 請稍等，應用程式將在瀏覽器中自動開啟
echo 如果瀏覽器沒有自動開啟，請手動前往: http://localhost:8501
echo.
echo 要停止應用程式，請按 Ctrl+C
echo.

python -m streamlit run app.py

pause