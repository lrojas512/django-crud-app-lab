from django.urls import path
from . import views

app_name = 'tracker'

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('workouts/', views.WorkoutList.as_view(), name='workout_list'),
    path('workouts/<int:pk>/', views.WorkoutDetail.as_view(), name='workout_detail'),
    path('workouts/create/', views.WorkoutCreate.as_view(), name='workout_create'),
    path('workouts/<int:pk>/update/', views.WorkoutUpdate.as_view(), name='workout_update'),
    path('workouts/<int:pk>/delete/', views.WorkoutDelete.as_view(), name='workout_delete'),
    
    path('exercises/', views.ExerciseList.as_view(), name='exercise_list'),
    path('exercises/create/', views.ExerciseCreate.as_view(), name='exercise_create'),
    path('exercises/<int:pk>/', views.ExerciseDetail.as_view(), name='exercise_detail'),
    path('exercises/<int:pk>/update/', views.ExerciseUpdate.as_view(), name='exercise_update'),
    path('exercises/<int:pk>/delete/', views.ExerciseDelete.as_view(), name='exercise_delete'),
]