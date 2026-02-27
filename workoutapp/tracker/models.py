from django.db import models
from django.urls import reverse

# Create your models here.
class Exercise(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    muscles_targeted = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name
    
class Workout(models.Model):
    WORKOUT_TYPES = (
        ('Cardio', 'Cardio'),
        ('Strength', 'Strength'),
        ('Flexibility', 'Flexibility'),
        ('HIIT', 'HIIT'),
    )

    name = models.CharField(max_length=100)
    workout_type = models.CharField(max_length=20, choices=WORKOUT_TYPES)
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    calories_burned = models.IntegerField()
    date = models.DateField()

    #many-many relationship with user model
    exercises = models.ManyToManyField('Exercise', blank=True)

    def __str__(self):
        return self.name
    

    def get_absolute_url(self):
        return reverse('tracker:workout_detail', kwargs={'pk': self.pk})