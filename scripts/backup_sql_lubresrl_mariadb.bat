@echo off
setlocal ENABLEEXTENSIONS ENABLEDELAYEDEXPANSION

REM === Configuración ===
set MYSQL_USER=admin
set MYSQL_PASSWORD=Lubresrl
set DATABASE_NAME=lubresrl

set NETWORK_DIR=\\192.168.1.254\archivos\coliva\Backups\Backup_SQLMariaDb
set LOCAL_DIR=C:\Backup-Projects
set LOG_DIR=%NETWORK_DIR%\logs
set TEMP_DIR=C:\BackupTemp

REM === Fecha y hora con formato seguro (PowerShell) ===
for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMdd_HHmm"') do set TIMESTAMP=%%i

set DUMP_DIR=%TEMP_DIR%\sql_%DATABASE_NAME%_%TIMESTAMP%
set LOG_FILE=%LOG_DIR%\dump_%DATABASE_NAME%_%TIMESTAMP%.log
set NETWORK_ZIP=%NETWORK_DIR%\dump_%DATABASE_NAME%_%TIMESTAMP%.zip
set LOCAL_ZIP=%LOCAL_DIR%\dump_%DATABASE_NAME%_%TIMESTAMP%.zip

REM === Crear carpetas si no existen ===
if not exist "%DUMP_DIR%" mkdir "%DUMP_DIR%"
if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"
if not exist "%LOCAL_DIR%" mkdir "%LOCAL_DIR%"
if not exist "%TEMP_DIR%" mkdir "%TEMP_DIR%"

REM === Limpiar archivos .zip antiguos (>7 días) ===
echo Limpiando respaldos antiguos... >> "%LOG_FILE%"

REM --- Mapear unidad de red ---
net use Z: "%NETWORK_DIR%" >nul 2>&1

forfiles /p Z:\ /m "*.zip" /d -7 /c "cmd /c echo Eliminando archivo de red: @file && del /f /q @path" >> "%LOG_FILE%" 2>&1

REM --- Desmapear unidad ---
net use Z: /delete >nul 2>&1

forfiles /p "%LOCAL_DIR%" /m "*.zip" /d -7 /c "cmd /c echo Eliminando archivo local: @file && del /f /q @path" >> "%LOG_FILE%" 2>&1

REM === Iniciar el dump ===
echo Iniciando dump de %DATABASE_NAME% >> "%LOG_FILE%"
"C:\Program Files\MariaDB 11.7\bin\mariadb-dump.exe" -u %MYSQL_USER% -p%MYSQL_PASSWORD% %DATABASE_NAME% > "%DUMP_DIR%\%DATABASE_NAME%_%TIMESTAMP%.sql" 2>> "%LOG_FILE%"

REM === Verificar resultado ===
if exist "%DUMP_DIR%\%DATABASE_NAME%_%TIMESTAMP%.sql" (
    echo Dump completado exitosamente >> "%LOG_FILE%"

    REM Comprimir a .zip (red)
    powershell -Command "Compress-Archive -Path '%DUMP_DIR%\*' -DestinationPath '%NETWORK_ZIP%'" >> "%LOG_FILE%" 2>&1
    if exist "%NETWORK_ZIP%" (
        echo Dump comprimido en red: %NETWORK_ZIP% >> "%LOG_FILE%"
    ) else (
        echo ERROR: Falló compresión en red >> "%LOG_FILE%"
    )

    REM Comprimir a .zip (local)
    powershell -Command "Compress-Archive -Path '%DUMP_DIR%\*' -DestinationPath '%LOCAL_ZIP%'" >> "%LOG_FILE%" 2>&1
    if exist "%LOCAL_ZIP%" (
        echo Dump comprimido local: %LOCAL_ZIP% >> "%LOG_FILE%"
    ) else (
        echo ERROR: Falló compresión local >> "%LOG_FILE%"
    )

    REM Limpiar carpeta temporal
    rmdir /S /Q "%DUMP_DIR%"
) else (
    echo ERROR: Dump de %DATABASE_NAME% falló. Ver log: %LOG_FILE%
)

endlocal
exit /b 0
