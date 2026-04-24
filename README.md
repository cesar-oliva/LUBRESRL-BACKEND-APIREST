# API-DJ-BACKEND
1- Crear archivo .env

#MYSQL
DB_MYSQL_HOST="" #host de conxion a la bd
DB_MYSQL_PORT="" #puerto a usar por la bd
DB_MYSQL_NAME="" #nombre de la base de datos
DB_MYSQL_ENGINE=django.db.backends.mysql
DB_MYSQL_USER="" #nombre de usuario
DB_MYSQL_PASSWORD="" #contraseña de usuario

# SUPERUSER
ADMIN_PASSWORD="" #clave para el usuario admin principal
TENANT_PASSWORD="" # clave para los usuarios admin de cada tenant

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