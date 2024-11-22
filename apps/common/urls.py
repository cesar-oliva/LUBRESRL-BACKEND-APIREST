from common.views.gender import GenderViewSet
from common.views.address import AddressViewSet


router = routers.DefaultRouter()
router.register(r'Gender',GenderViewSet)
router.register(r'Address',AddressViewSet)

urlpatterns =[
    path('',include(router.urls))
]