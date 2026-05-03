from django.shortcuts import render
from .models import *
from podcasts.models import Podcasts
from .forms import SortForm, SearchForm
import re
from nltk import jaccard_distance
import csv
import pickle

# Create your views here.

def load_obj(name ):
    with open(name + '.pkl', 'rb') as f:
        return pickle.load(f)

def index2(request):
	people = People.objects.order_by('pr_rank')
	# print(people)
	search_form = SearchForm()
	podcasts = Podcasts.objects.all()
	found = False
	name = ''
	searched = False
	rank = 'Pagerank Rankings'
	rank_link = "/advanced/definitions/#Pagerank"
	return render(request, 'index2.html', {'people': people, 'num_people': num_people, 'podcasts': podcasts, 'search_form': search_form, 'name': name, 'found': found, 'searched': searched, 'rank': rank, 'rank_link': rank_link})



def person_detail(request, person_id):
	person = People.objects.get(id=person_id)
	durations = Durations.objects.filter(guests=person.name)
	podcasts = Podcasts.objects.all()
	preds = Preds.objects.filter(person_id=person_id)
	if(str(person) in host_list):
		host = True
	else:
		host = False
	return render(request, 'person_detail.html', {'person': person, 'durations': durations, 'podcasts': podcasts, 'host': host, 'preds': preds})


def sort(request):
	podcasts = Podcasts.objects.all()
	form = SortForm(request.GET)
	search_form = SearchForm()
	print(form['cent'])
	sort = re.search(r'(?<=<input type="text" name="cent" value=")([^\"]+)', str(form['cent'])).group(0)
	if(sort=='pr'):
		people = People.objects.order_by('pr_rank')
		rank = 'Pagerank Rankings'
		rank_link = "/advanced/definitions/#Pagerank"
	if(sort=='hub'):
		people = People.objects.order_by('hub_rank')
		rank = 'Hub Rankings'
		rank_link = "/advanced/definitions/#HITS"
	if(sort=='auth'):
		people = People.objects.order_by('auth_rank')
		rank = 'Authority Rankings'
		rank_link = "/advanced/definitions/#HITS"
	if(sort=='deg'):
		people = People.objects.order_by('degree_rank')
		rank = 'Degree Centrality Rankings'
		rank_link = "/advanced/definitions/#Degree_centrality"
	if(sort=='close'):
		people = People.objects.order_by('close_rank')
		rank = 'Closeness Centrality Rankings'
		rank_link = "/advanced/definitions/#Closeness_centrality"
	if(sort=='bt'):
		people = People.objects.order_by('bt_rank')
		rank = 'Betweenness Centrality Rankings'
		rank_link = "/advanced/definitions/#Betweenness_centrality"

	found = False
	name = ''
	searched = False

	return render(request, 'index2.html', {'people': people, 'podcasts': podcasts, 'name': name, 'found': found, 'searched': searched, 'rank': rank, 'rank_link': rank_link})


def search(request):
	podcasts = Podcasts.objects.all()
	people = People.objects.order_by('pr_rank')
	form = SearchForm(request.GET)
	name = re.search(r'(?<=<input type="text" name="name" value=")([^\"]+)', str(form['name'])).group(0)
	searched = True
	rank = 'Pagerank Rankings'
	rank_link = "/advanced/definitions/#Pagerank"
	if(name in correct_spellings):
		found = True
		name_id = person_id[name]-1
		return render(request, 'index2.html', {'people': people, 'num_people': num_people, 'podcasts': podcasts, 'form': form, 'name': name, 'name_id': name_id, 'found': found, 'searched': searched, 'rank': rank, 'rank_link': rank_link})
	else:
		found = False
		pred = word_search(name, correct_spellings)
		pred_id = person_id[pred]-1
		return render(request, 'index2.html', {'people': people, 'num_people': num_people, 'podcasts': podcasts, 'form': form, 'name': pred, 'name_id': pred_id, 'found': found, 'searched': searched, 'rank': rank, 'rank_link': rank_link})


correct_spellings = []
with open("six_degrees/correct_spellings.csv", 'r', encoding="utf-8") as my_file:
    reader = csv.reader(my_file, delimiter='\t')
    for row in reader:
        correct_spellings.append(row[0])

host_list = []
with open("rankings/host_list.csv", 'r', encoding="utf-8") as my_file:
    reader = csv.reader(my_file, delimiter='\t')
    for row in reader:
        host_list.append(row[0])

person_id = load_obj('six_degrees/sorted_pr_dict')
num_people  = len(person_id)

def ngrams_split(lst, n):
    counts = dict()
    grams = [''.join(lst[i:i+n]) for i in range(len(lst)-n+1)]
    for gram in grams:
        if gram not in counts:
            counts[gram] = 1
        else:
            counts[gram] += 1
    return set(grams)

def levenshtein(s1, s2):
    if len(s1) < len(s2):
        return levenshtein(s2, s1)
    # len(s1) >= len(s2)
    if len(s2) == 0:
        return len(s1)
    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1 # j+1 instead of j since previous_row and current_row are one character longer
            deletions = current_row[j] + 1       # than s2
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row

    return previous_row[-1]

def word_search(target, words):
    low_score = 100
    prediction = ''
    words = [w for w in words if w[0]==target[0]]
    for i in range(len(words)):
        #test_word = list(words[i])
        score = jaccard_distance(ngrams_split(target,3), ngrams_split(words[i],3))   #levenshtein(target, words[i])
        if score<low_score:
            low_score=score
            #print(low_score)
            prediction = words[i]
            #print(words[i])
    return prediction#, low_score