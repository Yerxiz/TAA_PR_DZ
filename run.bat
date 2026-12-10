@echo off
chcp 65001 >nul

:: Проверяем наличие виртуального окружения и активируем его
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
) else if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
)

echo ===================================================
echo ПРИМЕР 1: Учебная система
echo ===================================================
python -m src.main -o example1_out.xml < tests/example1.txt
if %ERRORLEVEL% NEQ 0 goto :error

echo.
echo ===================================================
echo ПРИМЕР 2: Конфигурация датчиков
echo ===================================================
python -m src.main -o example2_out.xml < tests/example2.txt
if %ERRORLEVEL% NEQ 0 goto :error

echo.
echo ===================================================
echo ВСЁ ГОТОВО! Проверьте файлы example1_out.xml и example2_out.xml
echo ===================================================
pause
exit /b 0

:error
echo.
echo Произошла ошибка при выполнении! Проверьте логи выше.
pause
exit /b 1