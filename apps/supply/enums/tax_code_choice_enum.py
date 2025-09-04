from django.db import models

class TaxCodeChoice(models.IntegerChoices):
    INCENTIVE_FUND = 64, "Fondo Nacional De Incentivo Docente"
    PROPERTY_TRANSFER_TAX = 172, "Impuesto A La Transferencia De Inmuebles"
    GAINS_SPECIAL_RG830 = 210, "Ganancias Régimen Especial De Ingreso R.G. 830"
    INCOME_TAX = 217, "Impuesto A Las Ganancias"
    INCOME_TAX_ABROAD = 218, "Impuesto A Las Ganancias - Beneficiarios Del Exterior"
    PERSONAL_ASSETS = 219, "Impuesto Sobre Los Bienes Personales"
    EMERGENCY_GAMES_TAX = 466, "Gravamen De Emergencia A Premios De Juegos Y Concursos"
    VAT = 767, "Impuesto Al Valor Agregado"