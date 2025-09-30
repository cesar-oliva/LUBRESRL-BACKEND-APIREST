import graphene
import apps.supply.schema


class Query(
    apps.supply.schema.Query,   # hereda queries de supply
    #apps.rrhh.schema.Query,     # hereda queries de rrhh
    graphene.ObjectType
):
    pass

schema = graphene.Schema(query=Query)
