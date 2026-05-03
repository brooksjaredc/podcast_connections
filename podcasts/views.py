from django.shortcuts import render
from .models import Podcasts, Similar
from rankings.models import Durations, Preds
import pickle

def load_obj(name ):
    with open(name + '.pkl', 'rb') as f:
        return pickle.load(f)




# Create your views here.
def index1(request):
	podcasts = Podcasts.objects.all()
	# hosts_id = [person_id[host]-1 for host in podcasts.host_list]
	return render(request, 'index1.html', {'podcasts': podcasts})



def podcast_detail(request, podcast_id):
	podcast = Podcasts.objects.get(id=podcast_id)
	durations = Durations.objects.all()
	similar = Similar.objects.all()
	preds = Preds.objects.filter(podcast_id=podcast_id)
	return render(request, 'podcast_detail.html', {'podcast': podcast, 'durations': durations, 'similar': similar, 'preds': preds})




person_id = load_obj('six_degrees/sorted_pr_dict')