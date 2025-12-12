from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path("",views.home,name="home"),
    path("adminboard/",views.admin_dashboard,name="admin_dashboard"),
    path('categorylist/', views.categorylist, name='categorylist'),
    
    path('categoryadd/', views.add_category, name='add_category'),
    path('category_edit/<int:id>/', views.edit_category, name='edit_category'),
    path('category_delete/<int:id>/', views.delete_category, name='delete_category'),

    # Product
    path('product/list/', views.product_list, name='product_list'),
    path('product/add/', views.add_product, name='addproduct'),
    path('product/edit/<int:pk>/', views.edit_product, name='editproduct'),
    path('product/delete/<int:pk>/', views.delete_product, name='deleteproduct'),
    path("products/category/<int:category_id>/", views.product_filter, name="product_filter")

]



