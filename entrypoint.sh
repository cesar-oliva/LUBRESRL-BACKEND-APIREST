#!/bin/sh
set -e

echo "⏳ Esperando a MySQL..."
until mysqladmin ping -h "$DB_MYSQL_HOST" --silent; do
  echo "MySQL no disponible aún..."
  sleep 2
done

echo "✅ DB lista"

if [ "$RUN_MIGRATIONS" = "true" ]; then
  echo "📦 Migraciones..."
  python manage.py migrate --noinput
fi

if [ "$CREATE_SUPERUSER" = "true" ]; then
  echo "👤 Superuser..."

  python manage.py shell -c "
from django.contrib.auth import get_user_model;
User = get_user_model();
username = '$DJANGO_SUPERUSER_USERNAME';

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(
        username,
        '$DJANGO_SUPERUSER_EMAIL',
        '$DJANGO_SUPERUSER_PASSWORD'
    )
"
fi

echo "🚀 Start server"
exec "$@"