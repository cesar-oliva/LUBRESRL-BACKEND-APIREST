#!/bin/sh
set -e

echo "⏳ Esperando a que MySQL esté disponible..."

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
  echo "MySQL no disponible aún, esperando 3 segundos..."
  sleep 3
done

echo "✅ Base de datos accesible"

echo "📦 Migraciones base..."
python manage.py migrate contenttypes --noinput
python manage.py migrate auth --noinput
python manage.py migrate admin --noinput
python manage.py migrate sessions --noinput

echo "📦 Migraciones tenant..."
python manage.py makemigrations tenant --noinput || true
python manage.py migrate tenant --noinput || true

python manage.py migrate --noinput

echo "📁 static/media..."
mkdir -p /app/static /app/media

echo "📦 collectstatic..."
python manage.py collectstatic --noinput || true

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