from django.conf.urls import url
from . import views

urlpatterns = [
	url(r'^$', views.index2),
	url(r'^([0-9]+)/$', views.person_detail, name='person_detail'),
	url(r'sort/', views.sort, name='sort'),
	url(r'search/', views.search, name='search'),
]
