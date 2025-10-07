# import pytest
# import logging
# from unittest.mock import MagicMock
# from apps.supply.services.supplier_service import SupplierService
# from apps.supply.tests.factories.supplier_factory import SupplierFactory
# from apps.common.tests.factories.address_factory import AddressFactory


# logger = logging.getLogger(__name__)

# def test_create_supplier_with_valid_data():
#     service = SupplierService()
#     service.repo = MagicMock()

#     supplier_instance = SupplierFactory.build()
#     validated_data = {
#         "document_type": supplier_instance.document_type,
#         "document_number": supplier_instance.document_number,
#         "tax_condition": supplier_instance.tax_condition,
#         "tax_payer": supplier_instance.tax_payer,
#         "name": supplier_instance.name,
#         "website": supplier_instance.website,
#         "phone": supplier_instance.phone,
#         "email": supplier_instance.email,
#         "contact_person": supplier_instance.contact_person,
#         "suspended_subjects": supplier_instance.suspended_subjects,
#     }

#     logger.info(f"Validated data: {validated_data}")

#     created_supplier = MagicMock()
#     service.repo.create.return_value = created_supplier
#     result = service.create_supplier(validated_data)
#     service.repo.create.assert_called_once_with(**validated_data)
#     assert result == created_supplier

# def test_create_supplier_with_one_address():
#     service = SupplierService()
#     service.repo = MagicMock()

#     supplier_instance = SupplierFactory.build()
#     address_instance = AddressFactory.build()
#     validated_data = {
#         "document_type": supplier_instance.document_type,
#         "document_number": supplier_instance.document_number,
#         "tax_condition": supplier_instance.tax_condition,
#         "tax_payer": supplier_instance.tax_payer,
#         "name": supplier_instance.name,
#         "website": supplier_instance.website,
#         "phone": supplier_instance.phone,
#         "email": supplier_instance.email,
#         "contact_person": supplier_instance.contact_person,
#         "suspended_subjects": supplier_instance.suspended_subjects,
#         "addresses": [
#             {
#                 "street": address_instance.street,
#                 "street_type": address_instance.street_type,
#                 "town": address_instance.town,
#                 "number": address_instance.number,
#                 "floor": address_instance.floor,
#                 "apartment": address_instance.apartment,
#                 "neighborhood": address_instance.neighborhood,
#                 "block": address_instance.block,
#                 "lot": address_instance.lot,
#                 "house": address_instance.house,
#                 "additional_reference": address_instance.additional_reference,
#             },
#         ],
#     }

#     logger.info(f"Validated data: {validated_data}")

#     created_supplier = MagicMock()
#     service.repo.create.return_value = created_supplier
#     result = service.create_supplier(validated_data)
#     service.repo.create.assert_called_once_with(**validated_data)
#     assert result == created_supplier

# def test_create_supplier_with_more_address():
#     service = SupplierService()
#     service.repo = MagicMock()

#     supplier_instance = SupplierFactory.build()
#     address_instance = AddressFactory.build()
#     address_instance_2 = AddressFactory.build()
#     validated_data = {
#         "document_type": supplier_instance.document_type,
#         "document_number": supplier_instance.document_number,
#         "tax_condition": supplier_instance.tax_condition,
#         "tax_payer": supplier_instance.tax_payer,
#         "name": supplier_instance.name,
#         "website": supplier_instance.website,
#         "phone": supplier_instance.phone,
#         "email": supplier_instance.email,
#         "contact_person": supplier_instance.contact_person,
#         "suspended_subjects": supplier_instance.suspended_subjects,
#         "addresses": [
#             {
#                 "street": address_instance.street,
#                 "street_type": address_instance.street_type,
#                 "town": address_instance.town,
#                 "number": address_instance.number,
#                 "floor": address_instance.floor,
#                 "apartment": address_instance.apartment,
#                 "neighborhood": address_instance.neighborhood,
#                 "block": address_instance.block,
#                 "lot": address_instance.lot,
#                 "house": address_instance.house,
#                 "additional_reference": address_instance.additional_reference,
#             },
#             {
#                 "street": address_instance_2.street,
#                 "street_type": address_instance_2.street_type,
#                 "town": address_instance_2.town,
#                 "number": address_instance_2.number,
#                 "floor": address_instance_2.floor,
#                 "apartment": address_instance_2.apartment,
#                 "neighborhood": address_instance_2.neighborhood,
#                 "block": address_instance_2.block,
#                 "lot": address_instance_2.lot,
#                 "house": address_instance_2.house,
#                 "additional_reference": address_instance_2.additional_reference,
#             },
#         ],
#     }

#     logger.info(f"Validated data: {validated_data}")

#     created_supplier = MagicMock()
#     service.repo.create.return_value = created_supplier
#     result = service.create_supplier(validated_data)
#     service.repo.create.assert_called_once_with(**validated_data)
#     assert result == created_supplier