from django.urls import path
from states import views

urlpatterns = [
    path('karakalpakstan/', views.karakalpakstan),
    path('andijan/', views.andijan),
    path('bukhara/', views.bukhara),
    path('fergana/', views.fergana),
    path('jizzakh/', views.jizzakh),
    path('khorezm/', views.khorezm),
    path('namangan/', views.namangan),
    path('navoiy/', views.navoiy),
    path('kashkadarya/', views.kashkadarya),
    path('samarkand/', views.samarkand),
    path('sirdaryo/', views.sirdaryo),
    path('surkhandarya/', views.surkhandarya),
    path('tashkent-region/', views.tashkent_region),
    path('tashkent-city/', views.tashkent_city),
    ]
