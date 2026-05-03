from django.db import models
from datetime import datetime as dt
import ast
import pickle

def load_obj(name ):
    with open(name + '.pkl', 'rb') as f:
        return pickle.load(f)

person_id = load_obj('six_degrees/sorted_pr_dict')

# Create your models here.
class Podcasts(models.Model):
	"""docstring for Podcasts"""
	name = models.CharField(max_length=100)
	podcast_id = models.IntegerField(default=0)
	hosts = models.CharField(max_length=100)
	categories = models.CharField(max_length=100)
	imgurl = models.CharField(max_length=100)
	description = models.CharField(max_length=900, default='')
	percent_unique = models.FloatField(default=0.0)
	num_guests = models.IntegerField(default=0)
	num_unique = models.IntegerField(default=0)
	avg_day_diff = models.FloatField(default=0.0)
	active = models.BooleanField(default=False)
	premier = models.CharField(max_length=100, default='')
	avg_ep_lengths = models.CharField(max_length=100, default='')
	cat_bias = models.CharField(max_length=10, default='')
	close_rank = models.IntegerField(default=0)
	bt_rank = models.IntegerField(default=0)
	degree_rank = models.IntegerField(default=0)
	hub_leader_score = models.FloatField(default=0.0)
	bt_diff_leader_score = models.FloatField(default=0.0)


	def host_list(self):
		list = ast.literal_eval(self.hosts)
		list = [(person_id[host]-1, host) for host in list]
		return list

	def cat_list(self):
		list = ast.literal_eval(self.categories)
		return list

	def date(self):
		premier_date = (dt.strptime(self.premier, '%Y-%m-%d %H:%M:%S')).date()
		return premier_date

	def __str__(self):
		return self.name

class Similar(models.Model):
	podcast1 = models.CharField(max_length=100)
	podcast2 = models.CharField(max_length=100)
	podcast2_id = models.IntegerField(default=0)
	score = models.IntegerField(default=0)

