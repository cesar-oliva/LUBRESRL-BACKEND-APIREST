@echo off
setlocal ENABLEEXTENSIONS ENABLEDELAYEDEXPANSION

REM === Configura los parámetros de conexión ===
set MYSQL_USER=admin
set MYSQL_PASSWORD=Lubresrl

set NETWORK_DIR=\\192.168.1.254\archivos\coliva\Backups\Backup_MariaDb
set LOCAL_DIR=C:\Backup-Projects
set TEMP_DIR=C:\BackupTemp
set LOG_DIR=%NETWORK_DIR%\logs

REM === Obtener fecha y hora (formato robusto con PowerShell) ===
for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMdd_HHmm"') do set TIMESTAMP=%%i

set TEMP_BACKUP_PATH=%TEMP_DIR%\backup_%TIMESTAMP%
set LOG_FILE=%LOG_DIR%\backup_%TIMESTAMP%.log
set NETWORK_ZIP_PATH=%NETWORK_DIR%\backup_%TIMESTAMP%.zip
set LOCAL_ZIP_PATH=%LOCAL_DIR%\backup_%TIMESTAMP%.zip

REM === Crear directorios si no existen ===
if not exist "%TEMP_BACKUP_PATH%" mkdir "%TEMP_BACKUP_PATH%"
if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"
if not exist "%LOCAL_DIR%" mkdir "%LOCAL_DIR%"
if not exist "%TEMP_DIR%" mkdir "%TEMP_DIR%"

REM === Eliminar archivos .zip antiguos (más de 7 días) ===
echo Limpiando respaldos viejos >> "%LOG_FILE%"

REM === Mapear unidad de red temporal para forfiles ===
net use Z: "%NETWORK_DIR%" >nul 2>&1

forfiles /p Z:\ /m "*.zip" /d -7 /c "cmd /c echo Eliminando archivo de red: @file && del /f /q @path" >> "%LOG_FILE%" 2>&1
net use Z: /delete >nul 2>&1

forfiles /p "%LOCAL_DIR%" /m "*.zip" /d -7 /c "cmd /c echo Eliminando archivo local: @file && del /f /q @path" >> "%LOG_FILE%" 2>&1

REM === Backup físico con mariadb-backup ===
echo Iniciando backup físico en %TEMP_BACKUP_PATH% >> "%LOG_FILE%"
"C:\Program Files\MariaDB 11.7\bin\mariadb-backup.exe" ^
  --backup ^
  --target-dir="%TEMP_BACKUP_PATH%" ^
  --user=%MYSQL_USER% ^
  --password=%MYSQL_PASSWORD% >> "%LOG_FILE%" 2>&1

if !ERRORLEVEL! NEQ 0 (
    echo ERROR: Backup físico falló. Revisa el log en %LOG_FILE%
) else (
    echo Backup físico completado exitosamente >> "%LOG_FILE%"

    REM === Comprimir para red ===
    powershell -Command "Compress-Archive -Path '%TEMP_BACKUP_PATH%\*' -DestinationPath '%NETWORK_ZIP_PATH%'" >> "%LOG_FILE%" 2>&1
    if exist "%NETWORK_ZIP_PATH%" (
        echo Backup físico comprimido en red: %NETWORK_ZIP_PATH% >> "%LOG_FILE%"
    ) else (
        echo ERROR: Falló la compresión en red >> "%LOG_FILE%"
    )

    REM === Comprimir para local ===
    powershell -Command "Compress-Archive -Path '%TEMP_BACKUP_PATH%\*' -DestinationPath '%LOCAL_ZIP_PATH%'" >> "%LOG_FILE%" 2>&1
    if exist "%LOCAL_ZIP_PATH%" (
        echo Backup físico comprimido local: %LOCAL_ZIP_PATH% >> "%LOG_FILE%"
    ) else (
        echo ERROR: Falló la compresión local >> "%LOG_FILE%"
    )

    REM === Limpiar temporales ===
    rmdir /S /Q "%TEMP_BACKUP_PATH%"
)

endlocal
exit /b 0
