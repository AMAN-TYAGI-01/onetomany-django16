from django.db import models

# Create your models here.

class Department(models.Model):
    d_name=models.CharField(max_length=40)

    def __str__(self):
        return self.d_name



class Student1(models.Model):
    name=models.CharField(max_length=40)
    email=models.EmailField()
    contact=models.IntegerField()
    d_name=models.ForeignKey(Department,on_delete=models.PROTECT,related_name='aman')

    def __str__(self):
        return self.name





# many to many
class Fuel(models.Model):
    fuel_name=models.CharField(max_length=90, unique=True)



class Vehical(models.Model):
    v_name=models.CharField(max_length=50, unique=True)
    fuel_name=models.ManyToManyField(Fuel,related_name='vehical')


    # set purane data ko overright kar deta hai or add purane data me hi add ho jata hai 
    # set old entry ko remove kar deta hai ,

