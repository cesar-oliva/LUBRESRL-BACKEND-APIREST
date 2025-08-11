import os
import sys
import logging


def main():
    """Run administrative tasks."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    try:
        from django.core.management import execute_from_command_line
        import django

        django.setup()

        # Solo ejecuta loadDynamicDatabases si el comando es 'runserver'
        if len(sys.argv) > 1 and sys.argv[1] in ["runserver", "test"]:
            from apps.tenant.services.dynamic_db_loader_service import (
                loadDynamicDatabases,
            )

            loadDynamicDatabases()

    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django or project modules. "
            "Did you forget to activate your virtual environment?"
        ) from exc

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
