from django.urls import path
from .views import *

urlpatterns = [
    path('', project_list_view, name='list_view'),
    path('1/', project_detail_view1, name='detail_view1'),
    path('2/', project_detail_view2, name='detail_view2'),
    path('3/', project_detail_view3, name='detail_view3'),
]
