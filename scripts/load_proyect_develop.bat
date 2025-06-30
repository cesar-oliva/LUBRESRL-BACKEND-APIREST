REM Este script se encarga de cargar el proyecto en modo desarrollo

REM  activar el entorno virtual
call rest-lubresrl\.lubre\Scripts\activate

REM  cambiar al directorio del proyecto
cd rest-lubresrl-develop    

REM iniciar el servidor de desarrollo
start /B python manage.py runserver 192.168.20.253:8084 

REM regresar al directorio principal
cd ..