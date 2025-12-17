from django.shortcuts import render, redirect
from .models import Job
from .forms import JobForm

def job_list(request):
    jobs = Job.objects.all()
    return render(request, 'vacancies/job_list.html', {'jobs': jobs})

def job_create(request):
    # Якщо користувач відправив форму (натиснув кнопку "Створити")
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            form.save() # Зберігаємо в базу
            return redirect('job_list') # Перекидаємо назад на головну
    else:
        # Якщо користувач просто зайшов на сторінку
        form = JobForm()
    
    return render(request, 'vacancies/job_create.html', {'form': form})