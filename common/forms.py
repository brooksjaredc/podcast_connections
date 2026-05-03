from django import forms

class CommonForm(forms.Form):
	name1 = forms.CharField(label='Podcast 1', max_length=500)
	name2 = forms.CharField(label='Podcast 2', max_length=500)
	# path = forms.CharField(max_length=255)