import factory
from product.models import Category, Brand, Product



class CategoryFactory(factory.django.DjangoModelFactory):
    class Meta:
        
        model = Category
        
    name = factory.Sequence(lambda x: f"Category_{x + 1}")
    
    

class BrandFactory(factory.django.DjangoModelFactory):
    class Meta:
        
        model = Brand
        
    name = factory.Sequence(lambda x: f"Brand{x + 1}")
    

class ProductFactory(factory.django.DjangoModelFactory):
    class Meta:
        
        model = Product
        
    name = factory.Sequence(lambda x: f"Product{x + 1}")
    descriptions = "Not_important"
    is_digital = True
    
    brand = factory.SubFactory(BrandFactory)
    category = factory.SubFactory(CategoryFactory)