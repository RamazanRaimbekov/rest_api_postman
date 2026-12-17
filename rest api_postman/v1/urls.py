from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.routers import DefaultRouter

from .views import ProductViewSet


router = DefaultRouter()
router.register('products', ProductViewSet, basename='products')

urlpatterns = [
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

urlpatterns += router.urls


# GET /api/products/
# POST /api/products/
# GET /api/products/1/
# PUT /api/products/1/
# PATCH /api/products/1/
# DELETE /api/products/1/

