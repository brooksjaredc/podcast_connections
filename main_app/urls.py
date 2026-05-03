from django.conf.urls import url
from . import views

urlpatterns = [
	url(r'^$', views.index),
	# url(r'^([0-9]+)/$', views.person_detail, name='person_detail'),
]
