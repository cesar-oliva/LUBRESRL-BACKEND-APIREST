# Instrucciones de Copilot para Sarha Core

## Alcance y arquitectura

- El backend Django vive en `backend/`; las apps Core son `common`, `enterprise`, `rrhh` y `tenant`.
- Mantén límites claros entre apps y evita dependencias directas entre dominios que deban evolucionar como microservicios.
- Ubica los casos de uso y reglas de negocio en servicios tipados; deja las vistas y serializers enfocados en HTTP y validación de entrada/salida.
- Mantén persistencia y consultas reutilizables en repositorios o selectors. Añade abstracciones solo cuando aporten una frontera útil.
- Inyecta dependencias en los límites de aplicación; evita instanciar servicios concretos como atributos de clase en views o serializers.

## Database-per-Tenant

- Preserva el aislamiento por base de datos tenant en cada consulta, escritura y migración.
- Rechaza hosts o aliases de tenant desconocidos; nunca uses la base `default` como fallback para una petición tenant.
- Restaura el contexto del tenant de forma segura, incluso cuando una petición o tarea falla.
- Valida la configuración de conexiones y protege las credenciales; no registres secretos en código ni en logs.
- Añade pruebas de integración con bases de datos tenant separadas para cualquier cambio que afecte el aislamiento.

## Calidad y pruebas

- Usa type hints en servicios, repositorios, utilidades y APIs internas nuevas o modificadas.
- Usa `pytest` y `pytest-django` para pruebas unitarias y de integración.
- Usa Behave para aceptación BDD; escribe los features en español con `# language: es` y pasos `Dado`, `Cuando` y `Entonces`.
- Cubre reglas de negocio, permisos, errores y aislamiento de tenants; evita depender únicamente de mocks para probar el comportamiento multitenant.
- Ejecuta `python manage.py check` y las pruebas enfocadas que correspondan antes de cerrar un cambio. No ocultes fallos de migraciones o validaciones.

## Diagramas y cambios de modelo

- Cuando cambien modelos o relaciones de una app Core, actualiza `apps/<app>/diagrams/<app>.puml` y `apps/<app>/diagrams/<app>.json`.
- Mantén ambos diagramas sincronizados con los modelos reales, incluidos campos, claves primarias, relaciones y restricciones. El JSON debe ser compatible con ERD Editor.

## Flujo de trabajo

- Mantén los cambios quirúrgicos y conserva archivos de legado salvo autorización explícita para eliminarlos; prefiere archivarlos o desconectarlos cuando corresponda.
- Respeta el orden y las puertas de confirmación definidos por el usuario. En tareas por fases, detente al terminar cada fase y espera confirmación antes de comenzar la siguiente.
- Actualiza documentación y migraciones directamente relacionadas con el cambio.

## Control de Pendientes (Obligatorio antes de cada feature nueva)

- Mantener un archivo **`PENDIENTES.md`** en la raíz de `backend/` con la lista viva de deuda técnica, bugs conocidos, migraciones faltantes, tests incompletos o pasos sin definir en `Behave`.
- **Al iniciar cualquier feature o refactor nuevo:**
  1. Leer primero `backend/PENDIENTES.md`.
  2. Si existe algún pendiente relacionado con el módulo actual (o un bloqueo crítico P0/P1), avisarme **antes** de escribir código nuevo y proponer resolverlo primero.
- **Al finalizar cualquier tarea:**
  1. Marcar como resueltos los ítems completados en `PENDIENTES.md`.
  2. Si quedó algo sin terminar, postergado o fallando en `pytest` / `behave`, registrarlo explícitamente en `PENDIENTES.md` con su prioridad (`P0`, `P1`, `P2`) y el archivo/error exacto.
  3. Prohibido cerrar una tarea diciendo "listo" si se dejaron pendientes nuevos sin anotar.

## Compatibilidad Dual de Base de Datos (SQLite Dev ↔ MySQL/MariaDB Prod)

- En desarrollo local se permite usar **SQLite** para agilidad, pero **producción corre sobre MySQL/MariaDB**.
- Ninguna migración, consulta ORM o repositorio debe depender de comportamientos exclusivos de SQLite (ni de SQL crudo incompatible con MySQL/MariaDB).
- Toda la suite crítica (especialmente migraciones, restricciones `UNIQUE`/`FK`, transacciones y **aislamiento Database-per-Tenant**) debe poder ejecutarse contra **ambos engines** cambiando únicamente variables de entorno (`MYSQL_ENGINE` / `DB_ENGINE`).
- Antes de cerrar un cambio en modelos, migraciones o repositorios, verificar compatibilidad con MySQL/MariaDB.

## Ciberseguridad y Defensa Activa (Revisión obligatoria)

Actuar también como **Especialista en Ciberseguridad (AppSec / OWASP Top 10 & API Security)** en cada feature o refactor:

- **Aislamiento y autorización (Zero Trust):** Verificar siempre que ningún endpoint permita acceder a datos de otro tenant (IDOR / BOLA) ni operar sin permisos explícitos (prohibido `AllowAny` en escritura o datos personales).
- **Protección contra fuerza bruta y abusos:** Implementar/mantener **rate limiting / throttling** en DRF (especialmente en login, refresh de JWT, recuperación de contraseña y endpoints públicos) y bloqueo temporal ante intentos fallidos repetidos.
- **Validación estricta y anti-inyección:** Validar todos los inputs en serializers/servicios, evitar SQL crudo concatenado, sanitizar salidas y limitar tamaños de archivos en importadores (ej.: CSV de Anviz).
- **Secretos y encabezados seguros:** Prohibido hardcodear `SECRET_KEY`, contraseñas, tokens o claves Fernet. Configurar `DEBUG` como booleano estricto (`False` en producción), cookies/CORS restringidos y sin fuga de stacktraces al cliente.
- **Auditoría y trazabilidad:** Registrar en logs estructurados (sin guardar contraseñas ni tokens en texto plano) los intentos de login fallidos, accesos a hosts/tenants inválidos, cambios de permisos y acciones administrativas críticas.

## Flujo de Git y Push Automático (Solo con Tests en Verde)

- Cada vez que se complete y verifique un cambio o feature nueva:
  1. Verificar que no se incluyan secretos ni archivos locales en staging (`.env`, `.venv/`, `__pycache__/`, `db.sqlite3`).
  2. Ejecutar las validaciones obligatorias (`python manage.py check` y los tests `pytest` / `behave` que correspondan al cambio).
  3. **Solo para los test que funcionen correctamente**, ejecutar:
     - `git add` de los archivos modificados/nuevos relevantes.
     - `git commit -m "<tipo>(<alcance>): <resumen claro>"` siguiendo **Conventional Commits** (ej. `feat(security): ...`, `fix(tenant): ...`, `docs(erd): ...`).
     - `git push` a la rama actual del repositorio remoto.
- **Prohibido** hacer `commit` o `push` si hay tests fallando, errores de sintaxis o archivos con contraseñas/claves (`.env`).
  Mostrar el hash del/los commit(s), la rama actualizada, los tests que pasaron y qué archivos (si hubo alguno) quedaron fuera del commit por tener tests pendientes o fallando
