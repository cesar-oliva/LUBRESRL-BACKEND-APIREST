# API-DJ-BACKEND
1- Crear archivo `.env` con las variables requeridas por `config/settings.py`.
Generar `SECRET_KEY` con Django y `FERNET_SECRET_KEY` con Fernet; no reutilizar
las claves de ejemplo ni subir el archivo `.env`.

```dotenv
SECRET_KEY=
FERNET_SECRET_KEY=
DEBUG=False

DB_MYSQL_ENGINE=django.db.backends.mysql
DB_MYSQL_HOST=
DB_MYSQL_PORT=3306
DB_MYSQL_NAME=
DB_MYSQL_USER=
DB_MYSQL_PASSWORD=

# Opcional: caché compartida para throttling y lockout entre procesos.
# En despliegues multiproceso, configúrala para compartir los contadores.
# REDIS_URL=redis://localhost:6379/1

# Número de proxies confiables que agregan X-Forwarded-For; predeterminado: 0.
# Configurar solo según la topología real y la sanitización del proxy.
# NUM_PROXIES=1
```

Las variables antiguas `MYSQL_ENGINE`, `MYSQL_HOST`, `MYSQL_PORT`,
`MYSQL_DATABASE`, `MYSQL_USER` y `MYSQL_PASSWORD` siguen siendo aceptadas como
compatibilidad; si se definen ambas, prevalecen las `DB_MYSQL_*`.

La creación automática del superusuario en el entrypoint es opcional. Para
habilitarla, definir `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL` y
`DJANGO_SUPERUSER_PASSWORD` mediante el entorno de despliegue; si falta alguna
variable de un conjunto parcialmente configurado, el entrypoint falla.

2- Realizar primera migracion
3- crear superusuario Ingresar ./script/create_superuser_default
4- Ingresar a la aplicacion a traves del host y puerto
5- Crear el/los tenants o inquilinos
    Cuit : cuit
    Compania : nombre
    Db alias : alias que se le dara a la base de datos (este nombre buscara en los tenant)
    Db name : nombre de la base de datos para ese tenant
    Db user : nombre de usuario de la base de dato
    password: contraseña
    Db host: host de acceso a la base de datos
    Db port: numero de puerto

6- Realizar la migracion para cada uno de los tenants Ingresar ./script/migrate
7- crear el superusuario de cada tenant Ingresar ./script/create_superuser_tenant

HTTP Request
   ↓
VIEW (DRF)
   ↓
SERVICE (orquestador)
   ↓
PIPELINE (parseo)
   ↓
RULES (negocio)
   ↓
BUILDER (paths)
   ↓
STORAGE (filesystem)
   ↓
REPOSITORY (DB)
   ↓
MODEL