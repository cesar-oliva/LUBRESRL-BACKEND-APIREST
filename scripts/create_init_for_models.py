import os

APPS_DIR = "apps"

def generate_init(app_name, subdir):
    target_dir = os.path.join(APPS_DIR, app_name, subdir)
    
    if not os.path.isdir(target_dir):
        print(f"⚠️  {app_name}/{subdir} no existe. Saltando.")
        return

    py_files = [f for f in os.listdir(target_dir) if f.endswith(".py") and f != "__init__.py"]
    
    if not py_files:
        print(f"⚠️  {app_name}/{subdir} no contiene archivos .py relevantes. Saltando.")
        return

    imports = [f"from .{filename[:-3]} import *" for filename in py_files]

    init_path = os.path.join(target_dir, "__init__.py")
    with open(init_path, "w", encoding="utf-8") as f:
        f.write("\n".join(imports) + "\n")

    print(f"✅ __init__.py generado para {app_name}/{subdir} con {len(imports)} archivos.")

for app_name in os.listdir(APPS_DIR):
    app_path = os.path.join(APPS_DIR, app_name)
    if os.path.isdir(app_path):
        generate_init(app_name, "models")
        generate_init(app_name, "admins")

print("🎉 Todos los __init__.py de models/ y admins/ generados.")