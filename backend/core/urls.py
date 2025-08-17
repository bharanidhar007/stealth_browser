from rest_framework.routers import DefaultRouter
from .views import ProxyViewSet, AccountViewSet, CampaignViewSet, RunViewSet

router = DefaultRouter()
router.register('proxies', ProxyViewSet)
router.register('accounts', AccountViewSet)
router.register('campaigns', CampaignViewSet)
router.register('runs', RunViewSet)

urlpatterns = router.urls
