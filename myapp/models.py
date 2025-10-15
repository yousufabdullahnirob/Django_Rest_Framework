from django.db import models

# Create your models here.
class color (models.Model):
    color_name = models.CharField(max_length=100)
    def __str__(self):
        return self.color_name
class person(models.Model):
    color = models.ForeignKey(color, on_delete=models.CASCADE, 
                            null=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name
