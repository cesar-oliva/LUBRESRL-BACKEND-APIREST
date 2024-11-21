from common.views.view_gender import GenderViewSet
from common.views.view_address import AddressViewSet


router = routers.DefaultRouter()
router.register(r'Gender',GenderViewSet)
router.register(r'Address',AddressViewSet)

urlpatterns =[
    path('',include(router.urls))
]