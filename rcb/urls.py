from django.urls import path
from rcb.views import *
app_name='somthing big'
urlpatterns= [
    path('captain/', captain, name='captain'),
]