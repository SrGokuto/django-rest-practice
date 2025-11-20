from django.db import models

# Create your models here.
class Excuse(models.Model):
    class Category(models.TextChoices):
        WORK = 'work', 'Work'
        STUDY = 'study', 'Study'
        MIXED = 'mixed', 'Mixed'

    
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.MIXED,
    )

    power_level = models.IntegerField(default=1)
    times_used = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    student_name = models.CharField(max_length=100, blank=True, null=True)
    def __str__(self):
        return self.title