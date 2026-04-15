from django.urls import path
from testapp import views

urlpatterns = [
    # WORKOUTS
    path('', views.workout_list, name='workout_list'),
    path('workout/add/', views.add_workout, name='add_workout'),
    path('workout/<int:pk>/edit/', views.edit_workout, name='edit_workout'),
    path('workout/<int:pk>/delete/', views.delete_workout, name='delete_workout'),

    # MEALS
    path('meals/', views.meal_list, name='meal_list'),
    path('meal/add/', views.add_meal, name='add_meal'),
    path('meal/<int:pk>/edit/', views.edit_meal, name='edit_meal'),
    path('meal/<int:pk>/delete/', views.delete_meal, name='delete_meal'),
]
