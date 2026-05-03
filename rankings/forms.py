from django import forms

class SortForm(forms.Form):
	cent = forms.CharField(label='', max_length=100)

class SearchForm(forms.Form):
	name = forms.CharField(label='Name', max_length=100)

