from django.db import models


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.name
    


class Product(models.Model):
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name="categories")
    name = models.CharField(max_length=20)
    mfdate = models.DateField(auto_now=True)
    exdate = models.DateField()
    quantity = models.PositiveIntegerField(default=1)
    price= models.DecimalField(max_digits=10,decimal_places=2)
    image = models.ImageField(upload_to='Product/',null=True,blank=True)

def __str__(self):
    return self.name

