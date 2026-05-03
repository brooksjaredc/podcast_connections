from django.conf.urls import url
from . import views

urlpatterns = [
	url(r'^$', views.index3, name='index3'),
	url(r'get_path/', views.get_path, name='get_path'),
]