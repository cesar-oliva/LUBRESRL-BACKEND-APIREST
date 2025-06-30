#.\scripts\rename_and_fix_imports.py ..\rest-lubresrl-develop\

import os
import re
import inflect
from pathlib import Path

# Inicializa el conversor de plurales
p = inflect.engine()

# Carpeta raíz del proyecto
ROOT_DIR = Path("apps")

# Convertir CamelCase o PascalCase a snake_case
def camel_to_snake(name):
    s1 = re.sub(r'(.)([A-Z][a-z]+)', r'\1_\2', name)
    return re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s1).lower()

# Guardar archivos renombrados
renamed_files = []

# Recorremos todos los archivos .py
for app_path in ROOT_DIR.rglob("*.py"):
    if not app_path.is_file() or app_path.name == "__init__.py":
        continue

    parts = app_path.parts
    if len(parts) < 4:
        continue  # Saltar si no es apps/<modulo>/<carpeta>/<archivo>.py

    carpeta = parts[2]
    archivo = app_path.stem

    # Procesar carpeta: singular + snake_case
    carpeta_singular = p.singular_noun(carpeta) or carpeta
    carpeta_snake = camel_to_snake(carpeta_singular)
    archivo_snake = camel_to_snake(archivo)

    # Saltar si ya termina con _<carpeta_snake_case>
    if archivo_snake.endswith(f"_{carpeta_snake}"):
        continue

    # Crear nuevo nombre
    nuevo_nombre = f"{archivo_snake}_{carpeta_snake}.py"
    nuevo_path = app_path.with_name(nuevo_nombre)

    # Renombrar archivo
    os.rename(app_path, nuevo_path)

    # Guardar para reemplazar importaciones
    renamed_files.append({
        "old": app_path.with_suffix(""),
        "new": nuevo_path.with_suffix("")
    })

# Actualizar importaciones en todos los .py del proyecto
def actualizar_imports(renames, root_dir):
    for path in root_dir.rglob("*.py"):
        if not path.is_file():
            continue

        contenido = path.read_text(encoding="utf-8")
        original = contenido

        for cambio in renames:
            old_path = cambio["old"].as_posix().replace("/", ".")
            new_path = cambio["new"].as_posix().replace("/", ".")

            # Reemplazo de 'from ... import ...'
            contenido = re.sub(rf'\bfrom {re.escape(old_path)}\b', f'from {new_path}', contenido)
            # Reemplazo de 'import ...'
            contenido = re.sub(rf'\bimport {re.escape(old_path)}\b', f'import {new_path}', contenido)

        if contenido != original:
            path.write_text(contenido, encoding="utf-8")

# Aplicar cambios
actualizar_imports(renamed_files, ROOT_DIR.parent)

print("✅ Archivos renombrados si era necesario y las importaciones fueron actualizadas.")