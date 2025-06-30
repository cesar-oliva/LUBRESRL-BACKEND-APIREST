#python .\scripts\delete_migrations.py

import os
import sys
import shutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPS_DIR = os.path.join(BASE_DIR, 'apps')

def delete_migrations(apps_dir):
    total_deleted = 0
    for app_name in os.listdir(apps_dir):
        app_path = os.path.join(apps_dir, app_name)
        mig_path = os.path.join(app_path, 'migrations')

        if os.path.isdir(mig_path):
            # Borrar toda la carpeta migrations
            shutil.rmtree(mig_path)
            total_deleted += 1
            print(f"🧹 Carpeta 'migrations' eliminada en: {app_name}")

    print(f"\n✔️ Total de carpetas 'migrations' eliminadas: {total_deleted}")

if __name__ == '__main__':
    delete_migrations(APPS_DIR)