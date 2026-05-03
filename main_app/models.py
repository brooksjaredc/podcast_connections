from django.db import models


# Create your models here.
# class People(models.Model):
# 	name = models.CharField(max_length=100)
# 	pr_rank = models.IntegerField(default=0)
# 	hub_rank = models.IntegerField(default=0)
# 	auth_rank = models.IntegerField(default=0)
# 	close_rank = models.IntegerField(default=0)
# 	bt_rank = models.IntegerField(default=0)
# 	degree_rank = models.IntegerField(default=0)
# 	host_podcast = models.CharField(max_length=100)
# 	guest_podcast = models.CharField(max_length=100)
# 	host_podcasts = models.CharField(max_length=900, default='')
# 	guest_podcasts = models.CharField(max_length=900, default='')

# 	def __str__(self):
		# return self.name




# for index, row in df.iterrows():
# 	p = People(name=row['name'], host_bool=row['host_bool'], host_podcast=row['host_podcast'], guest_podcast=row['guest_podcast'])
# 	p.save()