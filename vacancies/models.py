from django.db import models

class Job(models.Model):
    # Статуси зайнятості (для випадаючого списку)
    EMPLOYMENT_CHOICES = [
        ('full', 'Повна зайнятість'),
        ('part', 'Часткова зайнятість'),
        ('freelance', 'Фріланс'),
    ]

    title = models.CharField(max_length=200, verbose_name="Назва вакансії")
    company = models.CharField(max_length=200, verbose_name="Компанія")
    location = models.CharField(max_length=100, verbose_name="Місто/Локація")
    description = models.TextField(verbose_name="Опис вакансії")
    salary_min = models.IntegerField(null=True, blank=True, verbose_name="Зарплата від")
    salary_max = models.IntegerField(null=True, blank=True, verbose_name="Зарплата до")
    employment_type = models.CharField(
        max_length=20, 
        choices=EMPLOYMENT_CHOICES, 
        default='full', 
        verbose_name="Тип зайнятості"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")

    def __str__(self):
        return f"{self.title} в {self.company}"

    class Meta:
        verbose_name = "Вакансія"
        verbose_name_plural = "Вакансії"
        ordering = ['-created_at'] # Сортувати від нових до старих