import os
import re

# Ajusta esta ruta si tu settings.py está en otro lugar
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SETTINGS_PATH = os.path.join(BASE_DIR, 'config', 'settings.py')

def corregir_installed_apps():
    print(f"🔍 Leyendo {SETTINGS_PATH}")
    if not os.path.isfile(SETTINGS_PATH):
        print(f"❌ No se encontró el archivo settings.py en {SETTINGS_PATH}")
        return

    with open(SETTINGS_PATH, 'r', encoding='utf-8') as f:
        contenido = f.read()

    # Buscar el bloque de LOCAL_APPS (simplificado)
    patron = re.compile(r'LOCAL_APPS\s*=\s*\[(.*?)\]', re.DOTALL)
    match = patron.search(contenido)

    if not match:
        print("❌ No se encontró la lista LOCAL_APPS en settings.py")
        return

    apps_raw = match.group(1)

    # Extraer cada app (strings) de la lista
    apps = re.findall(r"'([^']+)'", apps_raw)

    # Corregir apps sin 'apps.' al inicio y que están dentro de la carpeta apps/
    apps_corregidas = []
    for app in apps:
        if not app.startswith('apps.') and os.path.isdir(os.path.join(BASE_DIR, 'apps', app)):
            apps_corregidas.append(f"apps.{app}")
        else:
            apps_corregidas.append(app)

    # Reconstruir la lista con formato bonito
    apps_formateadas = ",\n    ".join(f"'{a}'" for a in apps_corregidas)
    nuevo_bloque = f"LOCAL_APPS = [\n    {apps_formateadas},\n]"

    # Reemplazar en el contenido original
    contenido_nuevo = patron.sub(nuevo_bloque, contenido)

    # Guardar cambios
    with open(SETTINGS_PATH, 'w', encoding='utf-8') as f:
        f.write(contenido_nuevo)

    print("✅ LOCAL_APPS corregido y actualizado en settings.py")


if __name__ == "__main__":
    corregir_installed_apps()