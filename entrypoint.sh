#!/bin/sh
set -e

echo "⏳ Esperando a que MySQL esté disponible..."
until python -c "import MySQLdb; MySQLdb.connect(host='$DB_MYSQL_HOST', user='$DB_MYSQL_USER', passwd='$DB_MYSQL_PASSWORD', db='$DB_MYSQL_NAME')" &> /dev/null; do
  echo "MySQL no disponible aún, esperando 3 segundos..."
  sleep 3
done
echo "✅ Base de datos lista"

echo "📦 Aplicando migraciones..."
python manage.py migrate --noinput

echo "👤 Creando superusuario si no existe..."
DJANGO_SUPERUSER_USERNAME=${DJANGO_SUPERUSER_USERNAME:-admin}
DJANGO_SUPERUSER_EMAIL=${DJANGO_SUPERUSER_EMAIL:-admin@example.com}
DJANGO_SUPERUSER_PASSWORD=${DJANGO_SUPERUSER_PASSWORD:-admin123}

python manage.py shell -c "
from django.contrib.auth import get_user_model;
User = get_user_model();
if not User.objects.filter(username='$DJANGO_SUPERUSER_USERNAME').exists():
    User.objects.create_superuser(
        '$DJANGO_SUPERUSER_USERNAME',
        '$DJANGO_SUPERUSER_EMAIL',
        '$DJANGO_SUPERUSER_PASSWORD'
    )
    print('Superusuario creado')
else:
    print('Superusuario ya existe')
"

echo "🚀 Iniciando servidor..."
exec "$@"