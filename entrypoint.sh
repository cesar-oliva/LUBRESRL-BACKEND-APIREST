#!/bin/sh
set -e

: "${MYSQL_ENGINE:?MYSQL_ENGINE no está definido}"
: "${MYSQL_HOST:?MYSQL_HOST no está definido}"
: "${MYSQL_USER:?MYSQL_USER no está definido}"
: "${MYSQL_PASSWORD:?MYSQL_PASSWORD no está definido}"
: "${MYSQL_DATABASE:?MYSQL_DATABASE no está definido}"
: "${MYSQL_PORT:=3306}"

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
python manage.py makemigrations tenant --noinput
python manage.py migrate tenant --noinput

python manage.py migrate --noinput

echo "📁 static/media..."
mkdir -p /app/static /app/media

echo "📦 collectstatic..."
python manage.py collectstatic --noinput

if [ -n "${DJANGO_SUPERUSER_USERNAME:-}${DJANGO_SUPERUSER_EMAIL:-}${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
  if [ -z "${DJANGO_SUPERUSER_USERNAME:-}" ] || \
     [ -z "${DJANGO_SUPERUSER_EMAIL:-}" ] || \
     [ -z "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
    echo "Configuración incompleta de DJANGO_SUPERUSER_*" >&2
    exit 1
  fi

  echo "👤 Configurando superusuario desde variables de entorno..."
  python manage.py shell -c '
import os
from django.contrib.auth import get_user_model

User = get_user_model()
username = os.environ["DJANGO_SUPERUSER_USERNAME"]
if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(
        username,
        os.environ["DJANGO_SUPERUSER_EMAIL"],
        os.environ["DJANGO_SUPERUSER_PASSWORD"],
    )
    print("Superusuario creado")
else:
    print("Superusuario ya existe")
'
  unset DJANGO_SUPERUSER_USERNAME DJANGO_SUPERUSER_EMAIL DJANGO_SUPERUSER_PASSWORD
else
  echo "No se configuraron credenciales de superusuario; se omite su creación."
fi

echo "🚀 Iniciando servidor..."
exec "$@"