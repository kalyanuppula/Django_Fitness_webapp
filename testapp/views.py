# COMPLETE tracker/views.py - Meal + Edit/Delete Added

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .models import Workout, Meal
from .forms import WorkoutForm, MealForm

# WORKOUT VIEWS
@login_required
def workout_list(request):
    workouts = Workout.objects.filter(user=request.user).order_by('-date')
    return render(request, 'testapp/workouts.html', {'workouts': workouts})

@login_required
def add_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout.save()
            return redirect('workout_list')
    else:
        form = WorkoutForm()
    return render(request, 'testapp/form.html', {'form': form, 'title': 'Add Workout'})

@login_required
def edit_workout(request, pk):
    workout = get_object_or_404(Workout, pk=pk, user=request.user)
    if request.method == 'POST':
        form = WorkoutForm(request.POST, instance=workout)
        if form.is_valid():
            form.save()
            return redirect('workout_list')
    form = WorkoutForm(instance=workout)
    return render(request, 'testapp/form.html', {'form': form, 'title': 'Edit Workout'})

@login_required
def delete_workout(request, pk):
    workout = get_object_or_404(Workout, pk=pk, user=request.user)
    if request.method == 'POST':
        workout.delete()
        return redirect('workout_list')
    return render(request, 'testapp/delete.html', {'workout': workout})

# MEAL VIEWS - COPIED & ADAPTED
@login_required
def meal_list(request):
    meals = Meal.objects.filter(user=request.user).order_by('-date')
    return render(request, 'testapp/meals.html', {'meals': meals})

@login_required
def add_meal(request):
    if request.method == 'POST':
        form = MealForm(request.POST)
        if form.is_valid():
            meal = form.save(commit=False)
            meal.user = request.user
            meal.save()
            return redirect('meal_list')
    else:
        form = MealForm()
    return render(request, 'testapp/form.html', {'form': form, 'title': 'Add Meal'})

@login_required
def edit_meal(request, pk):
    meal = get_object_or_404(Meal, pk=pk, user=request.user)
    if request.method == 'POST':
        form = MealForm(request.POST, instance=meal)
        if form.is_valid():
            form.save()
            return redirect('meal_list')
    form = MealForm(instance=meal)
    return render(request, 'testapp/form.html', {'form': form, 'title': 'Edit Meal'})

@login_required
def delete_meal(request, pk):
    meal = get_object_or_404(Meal, pk=pk, user=request.user)
    if request.method == 'POST':
        meal.delete()
        return redirect('meal_list')
    return render(request, 'testapp/delete.html', {'meal': meal})
