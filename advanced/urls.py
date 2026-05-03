from django.conf.urls import url
from . import views

urlpatterns = [
	url(r'^$', views.index5),
	url(r'centrality/', views.centrality, name='centrality'),
	url(r'evolution/', views.evolution, name='evolution'),
	url(r'categories/', views.categories, name='categories'),
	url(r'definitions/', views.definitions, name='definitions'),
	url(r'predictions/', views.predictions, name='predictions'),
]
