from .models import Cat, Bread
from django import forms


class CatForm(forms.ModelForm):
    class Meta:
        model = Cat
        fields = ['cat_name','cat_age','cat_for_adoptive']


class BreadForm(forms.ModelForm):
    class Meta:
        model = Bread
        fields = ['bread', 'adoptive_year', 'cat']