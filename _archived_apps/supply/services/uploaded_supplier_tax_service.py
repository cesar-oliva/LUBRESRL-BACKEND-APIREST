import logging
from apps.supply.pipelines.supplier_upload_pipeline import SupplierUploadPipeline


logger = logging.getLogger(__name__)

class UploadSupplierTaxService:
     """
    Servicio de orquestación liviana entre la capa de presentación (ViewSet)
    y el pipeline de procesamiento de archivos de proveedores.

    Responsabilidad:
        - Actuar como capa intermedia entre API y pipeline
        - Delegar completamente la lógica de procesamiento
        - Mantener desacoplada la vista del pipeline
        - Normalizar la interfaz de entrada/salida

    Nota:
        - Este servicio NO contiene lógica de negocio.
        - Su única función es coordinar la ejecución del pipeline.
        - Facilita testeo y reemplazo del pipeline sin afectar la API.
    """

    @staticmethod
    def process(raw: bytes, uploaded_file=None):
        """
        Ejecuta el pipeline de procesamiento del archivo de proveedores.

        Args:
            raw (bytes): Contenido binario del archivo subido.
            uploaded_file (optional): Archivo original (útil para logging o metadata).

        Returns:
            dict: Resultado del pipeline (estructura definida por SupplierUploadPipeline).

        Flujo:
            1. Recibe archivo desde la capa de presentación.
            2. Delega el procesamiento completo al pipeline.
            3. Devuelve el resultado sin modificaciones.

        Nota:
            - No realiza validaciones ni transformaciones.
            - No accede a base de datos ni servicios externos.
        """
        logger.info("Uploading supplier file", extra={"size": len(raw)})
        return SupplierUploadPipeline.run(raw, uploaded_file)