from django import forms

class PathForm(forms.Form):
	name1 = forms.CharField(label='Name 1', max_length=100)
	name2 = forms.CharField(label='Name 2', max_length=100)
	# path = forms.CharField(max_length=255)