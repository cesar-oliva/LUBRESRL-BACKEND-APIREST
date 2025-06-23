
import os
import ast

# BASE_DIR apunta a la raíz del proyecto (un nivel arriba de scripts/)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
APPS_DIR = os.path.join(BASE_DIR, 'apps')


def obtener_nombre_appconfig(path_apps_py):
    """Devuelve el valor de 'name' dentro del AppConfig."""
    with open(path_apps_py, 'r', encoding='utf-8') as file:
        tree = ast.parse(file.read())

    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            for body_item in node.body:
                if isinstance(body_item, ast.Assign) and body_item.targets[0].id == 'name':
                    if isinstance(body_item.value, ast.Constant):
                        return body_item.value.value
    return None


def verificar_apps():
    print("📦 Verificando configuración de apps...\n")
    for nombre_app in os.listdir(APPS_DIR):
        ruta_app = os.path.join(APPS_DIR, nombre_app)
        apps_py = os.path.join(ruta_app, 'apps.py')

        if os.path.isdir(ruta_app) and os.path.isfile(apps_py):
            expected_name = f'apps.{nombre_app}'
            actual_name = obtener_nombre_appconfig(apps_py)

            if actual_name is None:
                print(f"⚠️  No se pudo leer 'name' en {nombre_app}/apps.py")
            elif actual_name != expected_name:
                print(f"❌ App '{nombre_app}': name = '{actual_name}' → debería ser '{expected_name}'")
            else:
                print(f"✅ App '{nombre_app}': name correcto ('{actual_name}')")
    print("\n✅ Revisión finalizada.")


if __name__ == "__main__":
    verificar_apps()