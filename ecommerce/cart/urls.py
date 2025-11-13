
from django.urls import path
from cart import views




app_name='cart'

urlpatterns=[
     path('addtocart/<int:i>',views.AddtoCart.as_view(),name='addtocart'),
     path('cartview',views.CartView.as_view(),name='cartview'),
     path('cartdecrement/<int:i>',views.CartDecrement.as_view(),name='cartdecrement'),
     path('cartremove/<int:i>',views.CartRemove.as_view(),name='cartremove'),
     path('checkout',views.Checkout.as_view(),name='checkout'),
     path('payment', views.Payment.as_view(), name='payment'),
     path('paymentsuccess/<i>', views.PaymentSuccess.as_view(), name='paymentsuccess'),
     path('orders', views.Orders.as_view(), name='orders'),

]