from django.db import models

class TaxRegimeChoice(models.IntegerChoices):
    ALIENATION_OF_BS_CHANGE_AND_BS_FURNITURE = 78, "Enajenación Bs. de Cambio y Bs. Muebles"
    LOCATION_OF_WORK_AND_OR_SERVICES_NOT_EXECUTED_IN_DEPENDENCY_RELATIONSHIP = 94, "Locaciones de Obra y/o Servicios no Ejecutados en Relación de Dependencia"
  
