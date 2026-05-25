from django.urls import path
from .views import OrderGatewayView


urlpatterns = [
    path(
        'create-order/',
        OrderGatewayView.as_view(),
        name='create-order'
    ),
]