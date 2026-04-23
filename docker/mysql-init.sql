-- Crear las bases de datos adicionales
CREATE DATABASE IF NOT EXISTS sarha_api_lubresrl;
CREATE DATABASE IF NOT EXISTS sarha_api_intrasrl;

-- Dar permisos al usuario admin
GRANT ALL PRIVILEGES ON sarha_api_%.* TO 'admin'@'%';
FLUSH PRIVILEGES;