from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from .models import Task
from .forms import TaskForm


def dashboard(request):

    total_tasks = Task.objects.count()

    completed_tasks = Task.objects.filter(
        status='Completed'
    ).count()

    pending_tasks = Task.objects.exclude(
        status='Completed'
    ).count()

    context = {
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks
    }

    return render(
        request,
        'dashboard.html',
        context
    )





def task_list(request):

    tasks = Task.objects.all()

    return render(
        request,
        'task_list.html',
        {'tasks': tasks}
    )


def task_detail(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk
    )

    return render(
        request,
        'task_detail.html',
        {'task': task}
    )


def task_create(request):

    if request.method == 'POST':

        form = TaskForm(
            request.POST
        )

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm()

    return render(
        request,
        'task_form.html',
        {'form': form}
    )


def task_update(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk
    )

    if request.method == 'POST':

        form = TaskForm(
            request.POST,
            instance=task
        )

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm(
            instance=task
        )

    return render(
        request,
        'task_form.html',
        {'form': form}
    )


def task_delete(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk
    )

    if request.method == 'POST':
        task.delete()
        return redirect('task_list')

    return render(
        request,
        'task_delete.html',
        {'task': task}
    )