from django.db import models
from datetime import datetime as dt
import ast


# Create your models here.
class People(models.Model):
	name = models.CharField(max_length=100)
	person_id = models.IntegerField(default=0)
	pr_rank = models.IntegerField(default=0)
	hub_rank = models.IntegerField(default=0)
	auth_rank = models.IntegerField(default=0)
	close_rank = models.IntegerField(default=0)
	bt_rank = models.IntegerField(default=0)
	degree_rank = models.IntegerField(default=0)
	top_category = models.CharField(max_length=100, default='')
	host_podcast = models.CharField(max_length=100)
	guest_podcast = models.CharField(max_length=100)
	host_podcasts = models.CharField(max_length=900, default='')
	guest_podcasts = models.CharField(max_length=900, default='')

	def host_list(self):
		if(self.host_podcasts == ''):
			list = []
		else:
			list = ast.literal_eval(self.host_podcasts)
		return list

	def __str__(self):
		return self.name

class Durations(models.Model):

	podcast = models.CharField(max_length=100)
	podcast_id = models.IntegerField(default=0)
	guests = models.CharField(max_length=100)
	person_id = models.IntegerField(default=0)
	hours = models.CharField(max_length=100, default='')
	count = models.IntegerField(default=0)
	recent = models.CharField(max_length=100, default='')

	def date(self):
		recent_date = (dt.strptime(self.recent, '%Y-%m-%d %H:%M:%S')).date()
		return recent_date



	def __str__(self):
		return self.podcast

class Preds(models.Model):
	podcast = models.CharField(max_length=100)
	podcast_id = models.IntegerField(default=0)
	guest = models.CharField(max_length=100)
	person_id = models.IntegerField(default=0)
	prob = models.FloatField(default=0.0)

class TruePos(models.Model):
	podcast = models.CharField(max_length=100)
	podcast_id = models.IntegerField(default=0)
	guest = models.CharField(max_length=100)
	person_id = models.IntegerField(default=0)
	test_prob = models.FloatField(default=0.0)