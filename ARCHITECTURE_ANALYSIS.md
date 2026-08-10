Fecha: 2026-08-08

Resumen del análisis del workspace `sarha-dev` (backend + frontend + infra)

1) Inventario clave
- Backend: `sarha-dev/backend/` — Django 5, apps en `apps/`, settings: `config/settings.py`, entrypoint: `entrypoint.sh`, Dockerfile(s), requirements en `requirements/`.
- Frontend: `sarha-dev/frontend/` — Vite + React + TypeScript; `package.json`, `vite.config.ts`, Dockerfile.dev.
- Infra: `infra/docker/docker-compose-dev.yml` (dev compose), `infra/proxy/nginx.conf` (proxy folder exists).

2) Hallazgos importantes
- Multi-tenant: lógica en `apps.tenant` y middleware `TenantContextMiddleware`. Parece DB-per-tenant; falta documentación y proceso de migraciones por tenant.
- Seguridad: `SECRET_KEY` y `FERNET_SECRET_KEY` requeridos por env; `DEBUG` está tomado crudo desde env (sin coerción). Entrypoint crea superuser automáticamente.
- Contenedores: `Dockerfile.dev` para dev; no `Dockerfile.prod` claro. Entrypoint ejecuta migraciones y collectstatic en arranque.
- Frontend dev proxy apunta a `tenant.local:9000`; en prod falta pipeline para build+servir (CDN/nginx).
- Observabilidad y CI ausentes o mínimos (logs a consola, no Sentry/metrics, no CI visible).
- Dependencias: mezcla legacy (jQuery) con React; revisar para simplificar.

3) Riesgos
- Secrets expuestos/gestion insuficiente en prod.
- Migraciones automáticas pueden causar downtime o inconsistencias por tenant.
- Uso de dev server en entornos inadecuados (servir Vite dev server en staging/producción).

4) Recomendaciones priorizadas (corto -> largo)
- Harden settings: coerción de `DEBUG`, validación de env vars, centralizar configuración (django-environ / pydantic).
- Separar imágenes `Dockerfile.prod` y `Dockerfile.dev`; usar Gunicorn/Uvicorn en prod.
- Mover `collectstatic` y build de frontend a CI/CD; no en entrypoint runtime.
- Definir y documentar estrategia de multi-tenant + crear job de migraciones por tenant con logging/rollback.
- Introducir CI pipeline: lint, tests (pytest, vitest), build y push de imágenes.
- Añadir observabilidad: Sentry + métricas + healthchecks.

5) Comandos útiles (dev)
- Levantar dev compose:
  cd infra/docker && docker compose -f docker-compose-dev.yml up -d
- Build frontend local:
  cd sarha-dev/frontend && npm ci && npm run build
- Backend static build local:
  cd sarha-dev/backend && pip install -r requirements/requirements-stg.txt && python manage.py collectstatic --noinput

6) Próximos pasos sugeridos
- Implementar validación de env en `config/settings.py`.
- Crear `Dockerfile.prod` y job CI básico (lint/test/build/push).
- Diseñar workflow de migraciones por tenant.

Notas: este archivo resume el análisis realizado el 2026-08-08 y está pensado como referencia rápida para futuras consultas y decisiones de arquitectura.
