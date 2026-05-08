#!/bin/sh
set -e

echo "🚀 Entrypoint iniciado..."

# =========================
# DETECTAR BASE DE DATOS
# =========================
DB_ENGINE=${DB_ENGINE:-mysql}

if [ "$DB_ENGINE" = "mysql" ]; then
  echo "⏳ Esperando MySQL..."

  until python -c "
import MySQLdb
import os

try:
    MySQLdb.connect(
        host=os.getenv('MYSQL_HOST'),
        user=os.getenv('MYSQL_USER'),
        passwd=os.getenv('MYSQL_PASSWORD'),
        db=os.getenv('MYSQL_DATABASE'),
        port=int(os.getenv('MYSQL_PORT', '3306'))
    )
    exit(0)
except Exception:
    exit(1)
"; do
    echo "MySQL no disponible, reintentando..."
    sleep 3
  done

  echo "✅ MySQL listo"

else
  echo "📦 Usando SQLite (sin espera de DB)"
fi

# =========================
# MIGRACIONES
# =========================
echo "📦 Migraciones..."
python manage.py migrate --noinput

# =========================
# STATIC / MEDIA
# =========================
echo "📁 static/media..."
mkdir -p /app/static /app/media

echo "📦 collectstatic..."
python manage.py collectstatic --noinput || true

# =========================
# SUPERUSER
# =========================
echo "👤 superusuario..."

python manage.py shell -c "
from django.contrib.auth import get_user_model;
User = get_user_model();
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin','admin@example.com','admin123')
    print('Superusuario creado')
else:
    print('Superusuario ya existe')
"

echo "🚀 Iniciando servidor..."
exec "$@"