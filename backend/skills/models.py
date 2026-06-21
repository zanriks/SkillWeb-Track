from django.db import models
from core.models import User

class Skill(models.Model):
    """Справочник навыков"""
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=50, blank=True)

    class Meta:
        db_table = 'skills'
        ordering = ['name']

    def __str__(self):
        return self.name


class UserSkill(models.Model):
    """Связь пользователя и навыка"""
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_skills')
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='user_skills')
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='beginner')

    class Meta:
        db_table = 'user_skills'
        unique_together = ['user', 'skill']
        ordering = ['skill__name']

    def __str__(self):
        return f"{self.user.username} - {self.skill.name} ({self.level})"