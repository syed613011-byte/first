from django.urls import path
from csk.views import *
app_name='somthing'
urlpatterns= [
    path('captain/', captain, name='captain'),
]