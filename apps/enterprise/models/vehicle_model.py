from django.db import models
from apps.abstract.models.asset_base_model import AbstractAsset
from apps.common.utils.media_path_builder_util import MediaPathBuilder

class Vehicle(AbstractAsset):
    class Meta:
        app_label = 'enterprise'
        verbose_name = "vehicle"
        verbose_name_plural = "vehicles"
        ordering = ['license_plate',]

    def __str__(self):
        return f"{self.license_plate} - {self.brand} {self.model}"
      
    license_plate = models.CharField(verbose_name= "patente", max_length=7, unique=True)
    brand = models.CharField(verbose_name= "marca", max_length=50)
    model = models.CharField(verbose_name= "modelo", max_length=50)
    year = models.PositiveIntegerField(verbose_name= "año",)
    chassis_number = models.CharField(verbose_name= "nº chasis", max_length=100, unique=True)
    engine_number = models.CharField(verbose_name= "nº motor", max_length=100, unique=True)
    pdf_file = models.FileField(verbose_name='titulo',
                            upload_to=MediaPathBuilder(
                            base_folder="documents",
                            app_name="enterprise",
                            allowed_extensions=["pdf"]
                        ),null=True,blank=True)

    
            

