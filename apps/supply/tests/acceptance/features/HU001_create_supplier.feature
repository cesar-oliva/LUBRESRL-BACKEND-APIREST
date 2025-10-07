# blank
# blank=False → obligatorio en formularios / validaciones de Django (no se puede dejar vacío).
# blank=True → se permite dejar vacío en formularios y validaciones.
# null
# null=False → el campo no puede ser NULL en la base de datos.
# null=True → se permite que sea NULL en la base de datos.

Feature: gestionar proveedor
  Como responsable de compras
  Quiero gestionar proveedores (alta, consulta, modificación y baja)
  Para mantener un control actualizado de los datos y relaciones comerciales.

  Scenario: Crear un proveedor con datos válidos
    Given que no existe un proveedor con document_number "30123456789"
    And tengo los siguientes datos obligatorios completos:
      | Campo               | Valor           |
      | document_type       | 80              |
      | document_number     | 30123456789     |
      | name                | Empresa Srl     |
      | tax_condition       | 1               |
      | tax_payer           | cl              |

    And tengo al menos un domicilio con los siguientes datos:
      | Campo               | Valor             |
      | street              | Ruta 9 km         |
      | number              | 1306              |
      | city                | Pilar             |
      | town                | Buenos Aires      |
      | code                | 1629              |

    When intento registrar un nuevo proveedor
    Then el proveedor se guarda exitosamente en el sistema

# Scenario: Crear un proveedor con CUIT duplicado
#   Given que ya existe un proveedor con el CUIT 30710051859
#   When intento registrar un nuevo proveedor con ese CUIT
#   Then el sistema rechaza la operación
#   And muestra un mensaje indicando que el CUIT ya existe


# Scenario: Crear proveedor con CUIT duplicado
#   Given que ya existe un proveedor con CUIT "20123456789"
#   And intento registrar un proveedor con:
#     | Campo | Valor                   |
#     | Nombre | Otro Proveedor         |
#     | CUIT   | 20123456789          |
#     | Email  | otro@test.com.ar       |
#   When intento registrar un nuevo proveedor
#   Then el sistema rechaza la operación
#   And muestra un mensaje indicando que el CUIT ya existe


# Scenario: Consultar lista de proveedores
#   Given que existen proveedores registrados
#   When consulto el listado de proveedores
#   Then el sistema muestra todos los proveedores registrados

# Scenario: Consultar un proveedor específico
#   Given que existe un proveedor identificado en el sistema
#   When consulto los datos de ese proveedor con el CUIT
#   Then el sistema devuelve su información completa

# Scenario: Consultar un proveedor inexistente
#   When consulto un proveedor que no existe en el sistema
#   Then el sistema informa que no fue encontrado

# Scenario: Actualizar un proveedor con datos válidos
#   Given que existe un proveedor en el sistema
#   When actualizo sus datos con información válida
#   Then el sistema guarda los cambios correctamente

# Scenario: Actualizar un proveedor con datos inválidos
#   Given que existe un proveedor en el sistema
#   When intento actualizarlo con información inválida (por ejemplo, email incorrecto)
#   Then el sistema rechaza la operación
#   And muestra un mensaje de error indicando el motivo

# Scenario: Crear proveedor con email inválido
#   Given que no existe un proveedor con CUIT "20-87654321-0"
#   And intento registrar un proveedor con:
#     | Campo | Valor           |
#     | Nombre | Proveedor XYZ  |
#     | CUIT   | 20-87654321-0  |
#     | Email  | no-es-un-email |
#   When intento registrar un nuevo proveedor
#   Then el sistema rechaza la operación
#   And muestra un mensaje indicando que el email es inválido

# Scenario: Eliminar un proveedor existente
#   Given que existe un proveedor en el sistema
#   When lo elimino
#   Then el sistema lo elimina de la base de datos

# Scenario: Eliminar un proveedor inexistente
#   When intento eliminar un proveedor que no existe
#   Then el sistema informa que no fue encontrado

# Scenario: Crear un proveedor sin autenticación
#   Given que no estoy autenticado en el sistema
#   When intento registrar un nuevo proveedor
#   Then el sistema me deniega el acceso
#   And me informa que debo iniciar sesión

# Scenario: Consultar proveedores sin permisos
#   Given que estoy autenticado con un usuario sin permisos de consulta
#   When intento acceder al listado de proveedores
#   Then el sistema me deniega el acceso
#   And me informa que no tengo permisos suficientes
