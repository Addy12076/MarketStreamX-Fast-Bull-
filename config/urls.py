from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# Import the Views from your Apps
from apps.core.views import UserProfileView 
from apps.trading.views import PlaceOrderView  # <--- THIS WAS MISSING

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 1. Login & Security (JWT)
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # 2. User Profile (Balance & Avatar)
    path('api/profile/', UserProfileView.as_view(), name='profile'),

    # 3. Trading (Buy/Sell)
    path('api/trade/', PlaceOrderView.as_view(), name='place_order'),
]