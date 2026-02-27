from django import forms
from .models import Workout, Exercise

class ExerciseForm(forms.ModelForm):
    class Meta:
        model = Exercise
        fields = ['name', 'description', 'muscles_targeted']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['name', 'workout_type', 'duration', 'calories_burned', 'date', 'exercises']
        widgets = {
            'exercises': forms.CheckboxSelectMultiple(), 
        }