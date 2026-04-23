#!/bin/bash
# Espera a que la base de datos esté lista
host="$1"
shift
cmd="$@"

until mysql -h "$host" -u"$DB_USER" -p"$DB_PASSWORD" -e "SELECT 1;" >/dev/null 2>&1; do
  echo "⏳ Esperando base de datos..."
  sleep 2
done

exec $cmd