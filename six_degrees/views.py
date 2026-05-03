from django.shortcuts import render
from django.http import HttpResponseRedirect
from .forms import PathForm
import re
import csv
import networkx as nx
from nltk import jaccard_distance
import pickle

def load_obj(name ):
    with open(name + '.pkl', 'rb') as f:
        return pickle.load(f)

# Create your views here.

def index3(request):
	form = PathForm()
	name1 = ''
	name2 = ''
	path = ''
	length = ''
	return render(request, 'index3.html', {'form': form, 'name1': name1, 'name2': name2, 'path': path, 'length': length})




def get_path(request):
	form = PathForm(request.GET)
	# if form.is_valid():
		# feed into network
	# path = "Hello World!"
	name1 = re.search(r'(?<=<input type="text" name="name1" value=")([^\"]+)', str(form['name1'])).group(0)
	name2 = re.search(r'(?<=<input type="text" name="name2" value=")([^\"]+)', str(form['name2'])).group(0)
	path, length = generate_path(name1, name2)
	return render(request, 'index3.html', {'form': form, 'name1': name1, 'name2': name2, 'path': path, 'length': length})


G3 = nx.read_edgelist("six_degrees/six_degrees.edgelist", delimiter='\t')

correct_spellings = []
with open("six_degrees/correct_spellings.csv", 'r', encoding="utf-8") as my_file:
    reader = csv.reader(my_file, delimiter='\t')
    for row in reader:
        correct_spellings.append(row[0])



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

d = load_obj('six_degrees/podcast_id')
person_id = load_obj('six_degrees/sorted_pr_dict')

def generate_path(node1, node2):
    if(node1 not in correct_spellings):
        suggestion = word_search(node1, correct_spellings)
        message = ["Sorry, we couldn't find " + node1 + " in our database. Did you mean " + suggestion + "?"]
        path_length = 0
    elif (node2 not in correct_spellings):
        suggestion = word_search(node2, correct_spellings)
        message = ["Sorry, we couldn't find " + node2 + " in our database. Did you mean " + suggestion + "?"]
        path_length = 0
    else:
    
        path = nx.shortest_path(G3, node1, node2)
        path_length = nx.shortest_path_length(G3, node1, node2)
        message = []
        message.append(person_id[node1]-1)
        message.append(node1)
        #message = '<a target="_blank" href="">' + node1 + '</a>'
        
        for step in range(path_length+1):
            # print(step, path[step])
            if(step==0):
                continue
            if(step==1):
                if(G3[node1][path[1]]['attr'] == 'host'):
                    message.append(' is a host of ')
                else:
                    message.append(' was a guest on ')
                message.append(d[path[1]])
                message.append(path[1])
                #message += '<a target="_blank" href="">' + path[1] + '</a>'
                continue
            if(step % 2 == 0):
                if(G3[path[step-1]][path[step]]['attr']=='guest'):
                    if(step==2):
                        message.append(', who had as a guest ')
                        message.append(person_id[path[step]]-1)
                        message.append(path[step])
                        #message += ', who had as a guest ' + '<a target="_blank" href="">' + path[step] + '</a>'
                    else:
                        message.append(', who also had as a guest ')
                        message.append(person_id[path[step]]-1)
                        message.append(path[step])
                        #message += ', who also had as a guest ' + '<a target="_blank" href="">' + path[step] + '</a>'
                if(G3[path[step-1]][path[step]]['attr']=='host'):
                    message.append(', which is hosted by ')
                    message.append(person_id[path[step]]-1)
                    message.append(path[step])
                    #message += ', which is hosted by ' + '<a target="_blank" href="">' + path[step] + '</a>'
            if(step % 2 == 1):
                message.append(', who was a guest on ')
                message.append(d[path[step]])
                message.append(path[step])
                #message += ', who was a guest on ' + '<a target="_blank" href="">' + path[step] + '</a>'

    message.append('.')
    #print(message)
    return (message, path_length)
