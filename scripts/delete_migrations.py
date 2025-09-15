import os
import shutil

# Carpeta donde están tus apps
apps_folder = "apps"

# Recorremos cada app
for app_name in os.listdir(apps_folder):
    app_path = os.path.join(apps_folder, app_name)
    migrations_path = os.path.join(app_path, "migrations")
    
    if os.path.isdir(migrations_path):
        print(f"Limpiando migraciones de la app: {app_name}")
        
        # Borrar archivos .py (excepto __init__.py)
        for filename in os.listdir(migrations_path):
            file_path = os.path.join(migrations_path, filename)
            if filename != "__init__.py" and filename.endswith(".py"):
                os.remove(file_path)
                print(f"  Borrado: {filename}")
        
        # Borrar archivos .pyc
        for filename in os.listdir(migrations_path):
            if filename.endswith(".pyc"):
                os.remove(os.path.join(migrations_path, filename))
        
        # Borrar __pycache__ dentro de migrations
        pycache_path = os.path.join(migrations_path, "__pycache__")
        if os.path.isdir(pycache_path):
            shutil.rmtree(pycache_path)
            print(f"  Borrada carpeta: {pycache_path}")
    
    # Borrar __pycache__ dentro de la app
    app_pycache = os.path.join(app_path, "__pycache__")
    if os.path.isdir(app_pycache):
        shutil.rmtree(app_pycache)
        print(f"  Borrada carpeta: {app_pycache}")

print("✅ Todas las migraciones y carpetas __pycache__ han sido eliminadas.")
