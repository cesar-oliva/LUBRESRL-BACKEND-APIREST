# SARHA Backend

Backend Django REST Framework multi-tenant de SARHA.

## Puesta en marcha

1. Crear el archivo `.env`.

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

2. Realizar la primera migración:

   ```bash
   python manage.py migrate
   ```

3. Crear el superusuario por defecto con `scripts/create_superuser_default.py`.
4. Ingresar a la aplicación a través del host y puerto configurados.
5. Crear el/los tenants o inquilinos:
    Cuit : cuit
    Compania : nombre
    Db alias : alias que se le dara a la base de datos (este nombre buscara en los tenant)
    Db name : nombre de la base de datos para ese tenant
    Db user : nombre de usuario de la base de dato
    password: contraseña
    Db host: host de acceso a la base de datos
    Db port: numero de puerto

6. Realizar la migración para cada tenant con `scripts/migrate.py`.
7. Crear el superusuario de cada tenant con `scripts/create_superuser_tenant.py`.

## Aplicación de calidad

La app `quality` gestiona no conformidades y hallazgos del SGC, incluyendo:

- Clasificación múltiple: no conformidad, observación/desvío, oportunidad de
  mejora, reclamo e incidente.
- Registro de evidencias, prioridad, riesgo significativo y responsable.
- Acciones de contención y acciones correctivas.
- Análisis de causa raíz o justificación documentada de exención.
- Reprogramaciones con fecha original y justificación histórica inmutables.
- Verificación de eficacia antes de autorizar el cierre.
- Escalamiento a Dirección y trazabilidad completa del ciclo de vida.
- KPIs de vencimientos, plazos, antigüedad, eficacia y recurrencia.

### API

La API está disponible bajo `/api/quality/`:

| Recurso | Endpoint |
| --- | --- |
| Tipos de hallazgo | `/api/quality/finding-types/` |
| No conformidades | `/api/quality/non-conformities/` |
| Acciones correctivas | `/api/quality/actions/` |
| Verificaciones de eficacia | `/api/quality/effectiveness-verifications/` |
| Indicadores | `/api/quality/kpis/summary/` |

Acciones relevantes:

- `POST /api/quality/non-conformities/{id}/validate_finding/`
- `POST /api/quality/non-conformities/{id}/containment/`
- `POST /api/quality/non-conformities/{id}/escalate/`
- `POST /api/quality/non-conformities/{id}/close/`
- `POST /api/quality/actions/{id}/verify_effectiveness/`
- `GET /api/quality/actions/{id}/rescheduling_history/`

### Administración

La app está registrada en Django Admin y Unfold bajo el grupo **CALIDAD**.
Desde allí se administran hallazgos, tipos, acciones correctivas, contenciones,
verificaciones, historial y reprogramaciones.

## Pruebas

Desde `backend/`:

```bash
# Checks de Django
python manage.py check

# Unitarias e integración de quality
pytest apps/quality/tests/unit apps/quality/tests/integration -q

# Aceptación de quality
DJANGO_SETTINGS_MODULE=config.settings \
  behave -f progress --no-capture apps/quality/tests/acceptance/features
```

El runner general de aceptación continúa disponible en
`scripts/run_behave_acceptance_tests.py`.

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