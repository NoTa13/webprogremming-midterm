from django.urls import path
from . import views
from .views import ContactDetailView

urlpatterns = [
    path('', views.contact_list, name='contact_list'),
    path('add/', views.add_contact, name='add_contact'),
    path('<int:pk>/', ContactDetailView.as_view(), name='contact_detail'),
]
