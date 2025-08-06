import os

# Configuración
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPS_DIR = os.path.join(BASE_DIR, "apps")

# Línea a reemplazar
OLD_IMPORT = "from apps.abstract.models.audit_base_model import AbstractAudit"
NEW_IMPORT = "from apps.common.abstracts.audit_base_model import AbstractAudit"


def replace_imports_in_models():
    print("🔍 Buscando archivos en: apps/*/models/*.py")
    modified_files = 0

    for app_name in os.listdir(APPS_DIR):
        app_path = os.path.join(APPS_DIR, app_name)
        models_path = os.path.join(app_path, "models")

        if not os.path.isdir(models_path):
            continue

        for file_name in os.listdir(models_path):
            if not file_name.endswith(".py"):
                continue

            file_path = os.path.join(models_path, file_name)

            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            if OLD_IMPORT in content:
                new_content = content.replace(OLD_IMPORT, NEW_IMPORT)

                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(new_content)

                modified_files += 1
                print(f"✅ Reemplazado en: {file_path}")

    if modified_files == 0:
        print("ℹ️ No se encontró ninguna coincidencia para reemplazar.")
    else:
        print(f"\n✔️ Total de archivos modificados: {modified_files}")


if __name__ == "__main__":
    replace_imports_in_models()
