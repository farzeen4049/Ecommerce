from http.client import responses
from idlelib.debugobj import dispatch
from itertools import product

from django.shortcuts import render, redirect
from django.utils.decorators import method_decorator
from django.views import View
# Create your views here.

from cart.models import  Cart
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from shop.models import Product

from cart.forms import OrderForms

import razorpay

#add item to cart
class AddtoCart(View):
    def get(self,request,i):
        p=Product.objects.get(id=i)
        u=request.user
        try:
            c=Cart.objects.get(user=u,product=p)
            c.quantity+=1
            c.save()
        except:
            c=Cart.objects.create(user=u,product=p,quantity=1)
            c.save()

        return redirect('cart:cartview')

#display item
class  CartView(View):
    def get(self,request):
        u=request.user
        c=Cart.objects.filter(user=u)
        #to find sum
        total=0
        for i in c:
            total+=i.product.price*i.quantity

        context={'cart':c,'total':total}
        return render(request,'cartview.html',context)

class CartDecrement(View):
    def get(self, request, i):
        p=Product.objects.get(id=i)
        u=request.user
        try:
            c = Cart.objects.get(user=u, product=p)
            if(c.quantity>1):
                c.quantity-=1
                c.save()
            else:
                c.delete()
        except:
            pass
        return redirect('cart:cartview')

class CartRemove(View):
    def get(self, request, i):
        p=Product.objects.get(id=i)
        u=request.user
        try:
            c=Cart.objects.get(user=u, product=p)
            c.delete()
        except:
            pass
        return redirect('cart:cartview')


def checkstock(c):
    stock = True
    for i in c:
        if i.product.stock < i.quantity:
            stock = False
            break
    else:
        stock = True
    return stock

import uuid

class Checkout(View):
    def post(self,request):
        form_instance=OrderForms(request.POST)
        if form_instance.is_valid():
            o=form_instance.save(commit=False)
            u=request.user
            o.user=u
            c=Cart.objects.filter(user=u)
            total=0
            for i in c:
                total+=i.product.price*i.quantity
            print(total)
            o.amount=total

            o.save()
            if o.payment_method=="online":
                #razorpay concetion                #key id                 #secret
                client=razorpay.Client(auth=('rzp_test_RckyZtOnAzV6j3','JHc0oMA1gc7CAijifRXKDl03'))
                responses_payment=client.order.create(dict(amount=total*100,currency='INR'))
                print(responses_payment)
                id=responses_payment['id']
                o.order_id=id
                o.save()
                context={'payment':responses_payment}
                return render(request, 'payment.html', context)

            else:
                o.is_order=True
                uid=uuid.uuid4().hex[:14]
                id='order_COD'+uid
                o.is_order=id
                o.save()

                #order_item
                c=Cart.objects.filter(user=u)
                for i in c:
                    o=Order_items.objects.create(order=o, product=i.product, quantity=i.quantity)
                    o.save()
                    o.product.stock-=o.quantity
                    o.product.save()

                # cart delete

                c.delete()

                return render(request, 'payment.html')






    def get(self,request):
        u=request.user
        c=Cart.objects.filter(user=u)
        stock=checkstock(c)
        if stock:
            form_instance=OrderForms()
            context={'form':form_instance}
            return render(request,'checkoutform.html',context)
        else:
            messages.error(request,"Cant Place Order")
            return render(request,'checkoutform.html')

class Payment(View):
    def get(self,request):
        return  render(request,'payment.html')

# csrf_exempt()
from django.views.decorators.csrf import  csrf_exempt
from django.utils.decorators import method_decorator

from  django.contrib.auth.models import User
from django.contrib.auth import login
from cart.models import Order,Order_items

@method_decorator(csrf_exempt,name='dispatch')


class PaymentSuccess(View):
    def post(self,request,i):
        u=User.objects.get(username=i)
        login(request,u)

        response=request.POST

        print(response)
        id=response['razorpay_order_id']
        print(id)

        #order
        order=Order.objects.get(order_id=id)
        order.is_ordered=True
        order.save()

        #order_Item
        c=Cart.objects.filter(user=u)
        for i in c:
            o=Order_items.objects.create(order=order,product=i.product,quantity=i.quantity)
            o.save()
            o.product.stock-=o.quantity
            o.product.save()

        #cart delete

        c.delete()

        return render(request,'paymentsuccess.html')


class Orders(View):
    def get(self,request):
        u=request.user
        o=Order.objects.filter(is_ordered=True,user=u)
        context={'order':o}
        return render(request,'orders.html',context)