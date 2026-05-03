from django.shortcuts import render
from rankings.models import Durations
from podcasts.models import Podcasts
from .forms import CommonForm
import re

# Create your views here.
def index4(request):
	form = CommonForm()
	podcasts = Podcasts.objects.order_by('name')
	durations = Durations.objects.all()
	name1 = ''
	name2 = ''
	return render(request, 'index4.html', {'form': form, 'name1': name1, 'name2': name2, 'durations': durations, 'podcasts': podcasts})


def get_common(request):
	form = CommonForm(request.GET)
	
	# if form.is_valid():
		# feed into network
	# path = "Hello World!"
	podcasts = Podcasts.objects.order_by('name')
	id1 = re.search(r'(?<=<input type="text" name="name1" value=")([^\"]+)', str(form['name1'])).group(0)
	id2 = re.search(r'(?<=<input type="text" name="name2" value=")([^\"]+)', str(form['name2'])).group(0)
	durations1 = Durations.objects.filter(podcast_id=id1)
	durations2 = Durations.objects.filter(podcast_id=id2)
	return render(request, 'index4.html', {'form': form, 'id1': int(id1), 'id2': int(id2), 'durations1': durations1, 'durations2': durations2, 'podcasts': podcasts})