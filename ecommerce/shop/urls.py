
from django.urls import path
from shop import views




app_name='shop'

urlpatterns=[
    path('',views.Categoryview.as_view(),name='category'),
    path('product/<int:i>',views.Productview.as_view(),name='product'),
    path('productdetails/<int:i>',views.Detailview.as_view(),name='productdetails'),
    path('register',views.Registerview.as_view(),name='register'),
    path('login/',views.UserLogin.as_view(),name='login'),
    path('logout/',views.UserLogout.as_view(),name='logout'),
    path('addproduct',views.AddProduct.as_view(),name='addproduct'),
    path('addcategory',views.AddCategory.as_view(),name='addcategory'),
    path('addstock/<int:i>',views.AddStock.as_view(),name='addstock')

]
