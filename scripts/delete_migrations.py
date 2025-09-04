import os

# Carpeta donde están tus apps
apps_folder = "apps"

# Recorremos cada app
for app_name in os.listdir(apps_folder):
    app_path = os.path.join(apps_folder, app_name)
    migrations_path = os.path.join(app_path, "migrations")
    
    if os.path.isdir(migrations_path):
        print(f"Limpiando migraciones de la app: {app_name}")
        
        for filename in os.listdir(migrations_path):
            file_path = os.path.join(migrations_path, filename)
            
            # No borramos __init__.py
            if filename != "__init__.py" and filename.endswith(".py"):
                os.remove(file_path)
                print(f"  Borrado: {filename}")
                
        # Opcional: borrar archivos .pyc
        for filename in os.listdir(migrations_path):
            if filename.endswith(".pyc"):
                os.remove(os.path.join(migrations_path, filename))

print("✅ Todas las migraciones han sido eliminadas.")