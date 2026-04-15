from django import forms
from .models import Workout, Meal

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['name', 'sets', 'reps', 'date']
        widgets = {'date': forms.DateInput(attrs={'type': 'date'})}

class MealForm(forms.ModelForm):
    class Meta:
        model = Meal
        fields = ['calories', 'date']
