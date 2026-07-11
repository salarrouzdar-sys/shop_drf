import pytest

pytestmark = pytest.mark.django_db

class TestCategoryModel:
    
    def test_str_method(self, category_factory):
        
        new_object = category_factory(name = "Category_test")
        
        assert new_object.__str__() == "Category_test"


class TestBrandModel:
    
    def test_str_method(self, brand_factory):
        
        new_object = brand_factory(name = "Brand_test")
        
        assert new_object.__str__() == "Brand_test"
        
        
class TestProductModel:
    
    def test_str_method(self, product_factory):
        
        new_object = product_factory(name = "Product_test")
        
        assert new_object.__str__() == "Product_test"