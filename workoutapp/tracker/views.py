from django.db import models
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from .models import Workout, Exercise
from django.urls import reverse_lazy
from .forms import WorkoutForm, ExerciseForm
from django.utils.timezone import now
from django.contrib.auth.mixins import LoginRequiredMixin


# Create your views here.
class DashboardView(TemplateView):
    template_name = 'tracker/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['workouts'] = Workout.objects.order_by('-date')[:5]
        context['exercises_count'] = Exercise.objects.count()
        context['workouts_count'] = Workout.objects.count()
        context['calories_total'] = Workout.objects.aggregate(total=models.Sum('calories_burned'))['total'] or 0
        context['today'] = now().date()
        return context
    

class ExerciseList(ListView):
    model = Exercise
    template_name = 'tracker/exercise_list.html'
    context_object_name = 'exercises'

class ExerciseDetail(DetailView):
    model = Exercise
    template_name = 'tracker/exercise_detail.html'
    context_object_name = 'exercise'

class ExerciseCreate(LoginRequiredMixin, CreateView):
    model = Exercise
    form_class = ExerciseForm
    template_name = 'tracker/exercise_form.html'
    success_url = reverse_lazy('tracker:exercise_list')

class ExerciseUpdate(LoginRequiredMixin, UpdateView):
    model = Exercise
    form_class = ExerciseForm
    template_name = 'tracker/exercise_form.html'
    success_url = reverse_lazy('tracker:exercise_list')

class ExerciseDelete(LoginRequiredMixin, DeleteView):
    model = Exercise
    template_name = 'tracker/exercise_confirm_delete.html'
    success_url = reverse_lazy('tracker:exercise_list')

class WorkoutList(ListView):
    model = Workout
    template_name = 'tracker/workout_list.html'
    context_object_name = 'workouts'

class WorkoutDetail(DetailView):
    model = Workout
    template_name = 'tracker/workout_detail.html'
    context_object_name = 'workout'

class WorkoutCreate(LoginRequiredMixin, CreateView):
    model = Workout
    form_class = WorkoutForm
    template_name = 'tracker/workout_form.html'
    success_url = reverse_lazy('tracker:workout_list')
class WorkoutUpdate(LoginRequiredMixin, UpdateView):
    model = Workout
    form_class = WorkoutForm
    template_name = 'tracker/workout_form.html'
    success_url = reverse_lazy('tracker:workout_list')
class WorkoutDelete(LoginRequiredMixin, DeleteView):
    model = Workout
    template_name = 'tracker/workout_confirm_delete.html'
    success_url = reverse_lazy('tracker:workout_list')