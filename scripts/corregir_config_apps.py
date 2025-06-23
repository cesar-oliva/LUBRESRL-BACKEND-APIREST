# scripts/corregir_config_apps.py

import os
import ast
import astor

# BASE_DIR apunta a la raíz del proyecto (un nivel arriba de scripts/)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
APPS_DIR = os.path.join(BASE_DIR, 'apps')


class AppConfigModifier(ast.NodeTransformer):
    def __init__(self, nuevo_nombre):
        self.nuevo_nombre = nuevo_nombre

    def visit_ClassDef(self, node):
        for item in node.body:
            if isinstance(item, ast.Assign) and item.targets[0].id == 'name':
                item.value = ast.Constant(value=self.nuevo_nombre)
        return node


def corregir_name_en_apps_py(path, nombre_esperado):
    with open(path, 'r', encoding='utf-8') as file:
        tree = ast.parse(file.read())

    modificador = AppConfigModifier(nombre_esperado)
    tree_modificado = modificador.visit(tree)

    with open(path, 'w', encoding='utf-8') as file:
        file.write(astor.to_source(tree_modificado))


def verificar_y_corregir_apps():
    print("🛠️ Corrigiendo configuración de apps...\n")
    for nombre_app in os.listdir(APPS_DIR):
        ruta_app = os.path.join(APPS_DIR, nombre_app)
        apps_py = os.path.join(ruta_app, 'apps.py')

        if os.path.isdir(ruta_app) and os.path.isfile(apps_py):
            expected_name = f'apps.{nombre_app}'
            with open(apps_py, 'r', encoding='utf-8') as file:
                contenido = file.read()
                if f"name = '{expected_name}'" in contenido:
                    print(f"✅ App '{nombre_app}': ya está correcta.")
                    continue

            corregir_name_en_apps_py(apps_py, expected_name)
            print(f"🔧 App '{nombre_app}': corregido name → '{expected_name}'")
    print("\n✅ Corrección finalizada.")


if __name__ == "__main__":
    verificar_y_corregir_apps()