@echo off
rem Abre o site de estudos neste computador.
rem   abrir.bat            os seus dados
rem   abrir.bat exemplo    uma semana inventada, para ver como fica
rem Aqui nao tem acento de proposito: a janela preta do Windows troca as letras.

title Estudos
cd /d "%~dp0"
set "AMBIENTE=%USERPROFILE%\.virtualenvs\plataforma-estudos"
set "PYTHON=%AMBIENTE%\Scripts\python.exe"

if not exist "%PYTHON%" (
    echo.
    echo   Primeira vez: preparando o Python. Leva cerca de um minuto.
    py -3.13 -m venv "%AMBIENTE%" 2>nul || python -m venv "%AMBIENTE%" || goto erro
)
"%PYTHON%" -c "import flask, tzdata" 2>nul || "%PYTHON%" -m pip install --quiet --disable-pip-version-check -r requirements.txt || goto erro

"%PYTHON%" -X utf8 abrir.py %* || goto erro
exit /b 0

:erro
echo.
echo   Nao deu certo. A mensagem logo acima diz o motivo.
pause
exit /b 1
