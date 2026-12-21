# Pendientes actuales

Estado registrado el 20/12/2026. Estos puntos continúan sin resolver según la
última ejecución de las pruebas; volver a validarlos al retomarlos.

## Resueltos el 20/12/2026

- **Estandarización del patrón Repository en las apps Core:** los repositorios
  usan alias de base de datos explícitos, el borrado lógico usa `is_active` y
  los flujos Core pasan por servicios/repositorios sin servicios concretos
  almacenados en atributos de clase de serializers.
- **Diagramas ERD Editor:** las cuatro apps Core conservan solo
  `<app>.erd.json`, sincronizados con los modelos y con colores por dominio.

## P1. Hallazgos de seguridad resueltos

Auditoría de seguridad del 20/12/2026:

- [x] **Alta — Exposición de datos personales de empleados:** lectura anónima
  del listado y acciones de RR. HH. bloqueada; las operaciones requieren el
  permiso explícito `rrhh.view_employee` mediante
  `apps/rrhh/permissions.py` y `apps/rrhh/views/employee_view_set_view.py`.
  El contrato de campos del serializer se conserva para los usuarios
  autorizados.
- [x] **Alta — JWT no vinculado al tenant del Host:** los access y refresh
  tokens incluyen `tenant_db`; autenticación y refresh verifican el claim contra
  `request.tenant_db` en `apps/tenant/authentication.py` y
  `apps/tenant/token_serializers.py`. Los tokens emitidos antes de este cambio
  no tienen el claim y deben volver a emitirse iniciando sesión.
- [x] **Alta — Protección insuficiente ante fuerza bruta:** login limitado a
  20 intentos/IP/minuto y 5 intentos/usuario/minuto; bloqueo por 15 minutos
  después de 5 fallos usuario+IP o 20 fallos por IP. Usa `REDIS_URL` para
  compartir la caché en despliegues con varios procesos; sin esa variable queda
  la caché local de desarrollo. Las respuestas de credenciales inválidas y
  bloqueadas son genéricas.

## P2. Hardening de autenticación y auditoría pendiente

- **Media — Ciclo de vida JWT:** `config/settings.py:304-308` configura tokens
  de acceso de 120 minutos y refresh de 7 días, sin rotación ni blacklist.
  Reducir vigencia y habilitar rotación/revocación.
- **Media — CORS amplio:** `config/settings.py:177` permite todos los orígenes,
  pese a la lista explícita de la línea 179. Restringir los orígenes permitidos.
- **Media — Auditoría de autenticación/autorización incompleta:** EasyAudit
  está habilitado en `config/settings.py:129-130`, pero los errores de
  permisos y fallback no registran eventos estructurados. Evidencia:
  `apps/common/exceptions/exception_handler.py:89-99,104-132`. Añadir logging
  sanitizado para fallos 401/403 repetidos, sin secretos ni tokens.
- **Media — Headers/CSRF seguros por verificar:** no se hallaron ajustes
  explícitos HSTS, cookies seguras o `CSRF_TRUSTED_ORIGINS` en
  `config/settings.py`. Verificar la configuración efectiva de proxy/TLS antes
  de concluir que faltan en despliegue.

## P1. Configuración de base de datos para pytest

- [x] `config/settings.py` carga `.env` y prioriza `DB_MYSQL_*` para `default`,
  conservando compatibilidad con los nombres `MYSQL_*`. El backend configurado
  se confirmó como MySQL y la conexión real se estableció sin imprimir valores
  de configuración.
- [x] Se generaron las migraciones iniciales de `common`, `enterprise`, `rrhh`
  y `tenant`. Se creó la base aislada para pruebas y se preparó su esquema Core
  mediante un alias de migración no-default, respetando `TenantRouter`.
- [x] Se resolvió el bloqueo MariaDB 1044 de permisos DDL en la base aislada
  para pruebas.
- [x] `makemigrations --check --dry-run` no detectó cambios pendientes.
- [x] Revalidación actual con `pytest --reuse-db`: pasaron los 7 tests de
  integración y los 10 tests de seguridad; `python manage.py check` también
  pasó. No existe un marcador `mysql_only`.
- **Pendiente operativo por tenant:** `TenantRouter` excluye
  `common`, `enterprise` y `rrhh` de `default` intencionalmente. Al momento de
  esta verificación el registro de tenants está vacío y no hay aliases de DB
  tenant configurados; por eso el esquema de negocio de la base principal no
  se migró. Al registrar/conectar cada tenant, ejecutar
  `python manage.py tenants_migrate` para aplicar allí las migraciones Core.

## P2. Fallas existentes en calculadoras de vacaciones de `rrhh`

Tres casos continúan fallando:

- `test_calculate_vacation_for_tenure_less_than_6_months[start_date0-True-3]`
  en `apps/rrhh/tests/unit/test_antique_calculator_service.py`.
- `test_calculate_vacation_for_tenure_less_than_6_months[start_date1-True-0]`
  en `apps/rrhh/tests/unit/test_antique_calculator_service.py`.
- `test_calculate_antique_standard_end_date_none[start_date0-None-20]`
  en `apps/rrhh/tests/unit/test_vacation_calculator_service.py`.

Los resultados observados fueron `14` en vez de `0` en el segundo caso de
antigüedad menor a seis meses, y `21` en vez de `20` en el cálculo de antigüedad
sin fecha de fin. Revisar la dependencia de fechas actuales y las expectativas
de los casos; ajustar la regla o los tests con el criterio de negocio acordado.

## P2. Pasos BDD sin definición en Behave

- **Resultado pendiente:** el dry-run reportó 33 pasos sin definir en los
  features activos de `rrhh`, principalmente en los flujos de ausencias y
  cálculo de vacaciones otorgadas.
- **Impacto observado:** dos features terminaron con escenarios en error por
  pasos indefinidos; solo el feature de vacaciones restantes quedó sin error
  en ese dry-run.
- **Resolución:** implementar y asociar las definiciones Behave faltantes,
  manteniendo los textos de los features en español.
- **Verificación:** ejecutar `python -m behave --dry-run --no-junit --format=progress`
  desde `backend/` y confirmar que no quedan pasos indefinidos; luego correr la
  suite de aceptación completa.
