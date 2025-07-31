import os
import sys
import subprocess


def main():
    if len(sys.argv) != 2:
        print("Uso: python run_acceptance_tests.py <nombre_app>")
        sys.exit(1)

    app_name = sys.argv[1]
    features_path = os.path.join("apps", app_name, "tests", "acceptance", "features")

    if not os.path.exists(features_path):
        print(f"❌ No se encontró la ruta: {features_path}")
        sys.exit(1)

    # Configura variables de entorno
    os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
    os.environ["PYTHONPATH"] = "."

    # Limpia resultados anteriores
    allure_results_dir = "allure-results"
    if os.path.exists(allure_results_dir):
        import shutil

        shutil.rmtree(allure_results_dir)

    print(f"🔎 Ejecutando pruebas de aceptación para la app '{app_name}'...")
    result = subprocess.run(
        [
            "behave",
            "-f",
            "allure_behave.formatter:AllureFormatter",
            "-o",
            allure_results_dir,
            features_path,
        ]
    )

    if result.returncode != 0:
        print("❌ Error ejecutando behave")
        sys.exit(result.returncode)

    # Verifica que allure esté instalado
    try:
        subprocess.run(
            ["allure", "--version"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Error: Allure no está instalado o no está en el PATH.")
        print("   Podés instalarlo desde: https://docs.qameta.io/allure/")
        sys.exit(1)

    print("📊 Generando y abriendo el reporte Allure...")
    subprocess.run(["allure", "serve", allure_results_dir])


if __name__ == "__main__":
    main()
