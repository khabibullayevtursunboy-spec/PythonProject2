from django.urls import path
from .views import (
    TalabaListView,
    TalabaDetailView,
    TalabaCreateView,
    TalabaDeleteView
)

urlpatterns = [
    path('', TalabaListView.as_view(), name='talaba-list'),

    path(
        'talaba/<int:pk>/',
        TalabaDetailView.as_view(),
        name='talaba-detail'
    ),

    path(
        'add/',
        TalabaCreateView.as_view(),
        name='talaba-add'
    ),

    path(
        'delete/<int:pk>/',
        TalabaDeleteView.as_view(),
        name='talaba-delete'
    ),
]