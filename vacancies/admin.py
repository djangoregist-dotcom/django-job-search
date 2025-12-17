from django.contrib import admin
from .models import Job

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    # Які поля показувати в списку вакансій в адмінці
    list_display = ('title', 'company', 'location', 'salary_min', 'created_at')
    # По яких полях можна робити пошук в адмінці
    search_fields = ('title', 'company', 'description')
    # Фільтр справа (наприклад, по типу зайнятості)
    list_filter = ('employment_type', 'created_at')