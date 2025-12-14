from django.urls import path
from . import views



app_name = 'lenovo'
urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.insert,name='about'),
    path('insert_data/',views.insert_data,name='insert_data'),
    path('view/',views.view_laptops,name='view_data'),



]