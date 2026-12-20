from django.urls import path
from . import views

urlpatterns = [
    path('', views.TaskList.as_view(), name='task_list'),
    path('add/', views.TaskCreate.as_view(), name='task_add'),
    path('<int:pk>/edit/', views.TaskUpdate.as_view(), name='task_edit'),
    path('<int:pk>/delete/', views.TaskDelete.as_view(), name='task_delete'),
]