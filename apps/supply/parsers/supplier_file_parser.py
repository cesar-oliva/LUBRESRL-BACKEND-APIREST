# =========================
# ACTUALIZA LAS ALICUOTAS DE RETENCIONES DESDE FUENTE
# =========================
def parse_supplier_iibb_withholding_rates_from_txt(raw_text: str):
    """
    Parsea las alicuotas de IIBB de cada proveedor de un archivo TXT 
    a una lista de diccionarios.
    # ─── REGLA DE NEGOCIO ─────────────────────────────
    # Si el convenio es "CM", se reduce el porcentaje a la mitad
    """
    lines = raw_text.splitlines() # Divide el texto completo en líneas individuales
    data = [] # Lista donde vamos a guardar cada registro parseado
    for line in lines:
        if not line.strip() or not line[0].isdigit(): # Saltar líneas vacías o que no comiencen con número (CUIT)
            continue
        cuit = line[0:11].strip() # Extrae CUIT (posiciones fijas 0 a 11)
        # [2] toma el tercer caracter del slice
        cond = line[11:16][2].strip() if len(line[11:16]) >= 3 else "" # Extrae condición (subcampo dentro de posiciones 11 a 16)
        conv = line[16:18].strip() # Extrae convenio o tipo (posición 16 a 18)
        desde = line[20:28].strip() # Fecha "desde" (posición fija 20 a 28)
        hasta = line[30:38].strip() # Fecha "hasta" (posición fija 30 a 38)
        denominacion = line[40:192].rstrip() # Denominación del proveedor (texto largo fijo 40 a 192)
        porcentaje = line[192:197].strip() # Porcentaje de retención (posición 192 a 197)
        if not porcentaje or porcentaje == "-----": # Si el valor está vacío o con guiones, lo ponemos en 0
            porcentaje_val = 0
        else:
            try:
                porcentaje_val = float(porcentaje) # Intenta convertir el porcentaje a float
            except ValueError:
                porcentaje_val = 0 # Si falla la conversión, se asigna 0
        if conv == "CM" and porcentaje_val: # Si el convenio es "CM", se reduce el porcentaje a la mitad
            porcentaje_val = porcentaje_val / 2
        porcentaje_final = str(porcentaje_val) # Guardamos porcentaje final como string (siempre)
        record = { # Arma el diccionario con los datos del proveedor
            "CUIT": cuit,
            "COND": cond,
            "CONV": conv,
            "DESDE": desde,
            "HASTA": hasta,
            "DENOMINACION": denominacion,
            "PORCENTAJE": porcentaje_final,
        }
        data.append(record) # Agrega el registro a la lista final
    return data # Devuelve la lista completa de proveedores parseados