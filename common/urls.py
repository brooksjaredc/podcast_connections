from django.conf.urls import url
from . import views

urlpatterns = [
	url(r'^$', views.index4, name='index4'),
	url(r'get_common/', views.get_common, name='get_common'),
]