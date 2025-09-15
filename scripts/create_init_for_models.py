import os

APPS_DIR = "apps"

def generate_models_init(app_name):
    models_dir = os.path.join(APPS_DIR, app_name, "models")
    if not os.path.isdir(models_dir):
        return

    imports = []
    for filename in os.listdir(models_dir):
        if filename.endswith(".py") and filename != "__init__.py":
            module_name = filename[:-3]
            imports.append(f"from .{module_name} import *")

    init_path = os.path.join(models_dir, "__init__.py")
    with open(init_path, "w", encoding="utf-8") as f:
        f.write("\n".join(imports) + "\n")

    print(f"✅ __init__.py generado para {app_name}/models con {len(imports)} archivos.")

for app_name in os.listdir(APPS_DIR):
    app_path = os.path.join(APPS_DIR, app_name)
    if os.path.isdir(app_path):
        generate_models_init(app_name)

print("🎉 Todos los __init__.py de models/ generados.")