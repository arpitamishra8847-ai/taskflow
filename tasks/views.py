from django.shortcuts import render

from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Task

class TaskList(ListView):
    model = Task

class TaskCreate(CreateView):
    model = Task
    fields = ['title', 'description', 'completed']
    success_url = reverse_lazy('task_list')

class TaskUpdate(UpdateView):
    model = Task
    fields = ['title', 'description', 'completed']
    success_url = reverse_lazy('task_list')

class TaskDelete(DeleteView):
    model = Task
    success_url =reverse_lazy('task_list')