from apps.supply.pipelines.supplier_upload_pipeline import SupplierUploadPipeline


class UploadSupplierTaxService:
    """
    Servicio puente entre el ViewSet y el Pipeline.
    No contiene lógica de negocio, solo orquesta ejecución y normaliza respuesta.
    """

    @staticmethod
    def process(raw: bytes, uploaded_file=None):
        return SupplierUploadPipeline.run(raw, uploaded_file)