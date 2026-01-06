from django.urls import path
from .views import *

urlpatterns = [
    path('items/', items_list_create),
    path('items/<int:pk>/', items_detail),

    path('orders/', order_list_create),
    path('orders/<int:pk>/', order_detail),

    path('customers/', customer_list_create),
    path('customers/<int:pk>/', customer_detail),
]
