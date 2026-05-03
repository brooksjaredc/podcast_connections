from django.shortcuts import render
# from .models import People

# Create your views here.

def index(request):
	# people = People.objects.all()
	return render(request, 'index.html')


# p = People(name='Joe Rogan', host_bool=True, host_podcast='The Joe Rogan Experience', guest_podcast='The Duncan Trussell Family Hour')
# p.save()


# def person_detail(request, person_id):
# 	person = People.objects.get(id=person_id)
# 	return render(request, 'person_detail.html', {'person': person})



# class Person:
# 	def __init__(self, name, host_bool, host_podcast, guest_podcast):
# 		self.name = name
# 		self.host_bool = host_bool
# 		self.host_podcast = host_podcast
# 		self.guest_podcast = guest_podcast


# people = [
# 	Person('Joe Rogan', True, 'The Joe Rogan Experience', 'The Duncan Trussell Family Hour'),
# 	Person('Duncan Trussell', True, 'The Duncan Trussell Family Hour', 'The Joe Rogan Experience'),
# 	Person('Ari Shaffir', True, "Ari Shaffir's Skeptic Tank", "Bertcast's podcast"),
# 	Person('Jon Ronson', False, '', 'The Joe Rogan Experience')
# ]