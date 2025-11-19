from django.urls import path
from chatgptapp import views
urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('products/',views.products,name='products'),
    path('services/',views.services,name='services'),
    path('gallery/',views.gallery,name='gallery'),
]