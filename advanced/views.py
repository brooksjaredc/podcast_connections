from django.shortcuts import render
from rankings.models import Preds, TruePos

# Create your views here.
def index5(request):
	return render(request, 'index5.html')

def centrality(request):
	return render(request, 'centrality.html')

def evolution(request):
	return render(request, 'evolution.html')

def categories(request):
	return render(request, 'categories.html')

def definitions(request):
	return render(request, 'definitions.html')

def predictions(request):
	preds = Preds.objects.all()
	truepos = TruePos.objects.all()
	return render(request, 'predictions.html', {'preds': preds, 'truepos': truepos})

