from django.db import models
import uuid
# Create your models here.

class BaseModel(models.Model):
    uid=models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True)
    created_at=models.DateField(auto_created=True)
    updated_at=models.DateField(auto_created=True)
    
    class Meta:
        abstract = True

class Product(BaseModel):
    product_name=models.CharField(max_length=100)
    product_slug=models.SlugField(unique=True)
    product_description=models.TextField()
    product_price=models.IntegerField(default=0)
    product_demo_field=models.IntegerField(default=0)
    
    
class ProductMetaInformation(BaseModel):
    product=models.OneToOneField(Product, on_delete=models.CASCADE, related_name='product_meta_information')
    product_measuring_unit=models.CharField(max_length=100, choices=(('kg','kg'),('g','g'),('l','l'),('ml','ml'),('pcs','pcs'), (None,'None')), default='None')
    product_quantity=models.CharField(null=True, blank=True)
    is_restricted=models.BooleanField(default=False)
    restricted_quantity=models.IntegerField(default=0)
class ProductImages(BaseModel):
    product=models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_images')
    product_images=models.ImageField(upload_to='product_images')