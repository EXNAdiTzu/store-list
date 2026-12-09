from django.urls import path

from . import views

urlpatterns = [
    path('', views.item_list, name='item_list'),
    path('add/', views.add_item, name="item_add"),
    path("<int:pk>/edit/", views.item_edit, name="item_edit"),
    path('<int:pk>/toggle/', views.item_toggle, name="item_toggle"),
    path("<int:pk>/delete/", views.item_delete, name = "item_delete"),
]