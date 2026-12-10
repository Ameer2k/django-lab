from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
# Create your models here.
class Cat(models.Model):
    cat_name = models.CharField(max_length=80, null=True)
    cat_age = models.PositiveIntegerField(null=True)
    cat_for_adoptive = models.BooleanField(default=False)


    def __str__(self):
        return f"{self.cat_name} {self.cat_age}"

    class Meta:
        db_table = "cat"

class Bread(models.Model):
    bread = models.CharField(max_length=80)
    adoptive_year = models.PositiveIntegerField(validators=[
        MaxValueValidator(2030),
        MinValueValidator(1600)
    ])

    # ForeignKey(): 1 to many relationships
    cat = models.ForeignKey(Cat,on_delete=models.CASCADE,related_name='Cats_bread')

    def __str__(self):
        return f'{self.bread} {self.adoptive_year}'

    class Meta:
        db_table = 'cats'