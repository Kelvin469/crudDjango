from django.db import models



class Laptops(models.Model):
    lp_name = models.CharField(max_length=50)
    lp_price = models.IntegerField()
    lp_qty = models.IntegerField()
    lp_desc= models.TextField()
    lp_img = models.ImageField(upload_to = 'lenovo/')

# Create your models here.
