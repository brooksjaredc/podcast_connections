from django.conf.urls import url
from . import views

urlpatterns = [
	url(r'^$', views.index1, name='index1'),
	url(r'^([0-9]+)/$', views.podcast_detail, name='podcast_detail'),
]