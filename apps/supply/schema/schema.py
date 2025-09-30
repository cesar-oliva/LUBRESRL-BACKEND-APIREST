import graphene
from graphene_django import DjangoObjectType
from apps.supply.models.supplier_model import Supplier

class SupplierType(DjangoObjectType):
    class Meta:
        model = Supplier
        fields = ["document_number", "name", "tax_condition"]

class Query(graphene.ObjectType):
    suppliers = graphene.List(SupplierType)

    def resolve_suppliers(root, info):
        return Supplier.objects.all()
