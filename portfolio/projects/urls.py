from django.urls import path
from .views import *

urlpatterns = [
    path('', project_list_view, name='list_view'),
    path('1/', project_detail_view1, name='detail_view1'),
    path('contact/', personal_info, name='personal info'),
]
