from itertools import product

from django.shortcuts import render,redirect

# Create your views here.
from django.views import View
from shop.models import Category,Product



class Categoryview(View):
    def get(self,request):
        c=Category.objects.all()
        context={'Category':c}
        return render(request,'categories.html',context)

class Productview(View):
    def get(self,request,i):
        c=Category.objects.get(id=i)
        context={'category':c}
        return render(request,'product.html',context)

class Detailview(View):
    def get(self,request,i):
        p=Product.objects.get(id=i)
        context={'product':p}
        return render(request,"productdetails.html",context)

from shop.forms import RegisterForm,LoginForm,ProductForm,CategoryForm,StockForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout

class Registerview(View):
    def post(self, request):
        form_instance=RegisterForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:login')
        else:
            return render(request, 'register.html', {'form':form_instance})

    def get(self, request):
        form_instance=RegisterForm()
        context={'form':form_instance}
        return render(request, 'register.html', context)

class UserLogin(View):
    def post(self, request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            u=form_instance.cleaned_data['username']
            p=form_instance.cleaned_data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                return redirect('shop:category')
            else:
                return render(request, 'login.html', {'form':form_instance})


    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request, 'login.html', context)



class UserLogout(View):
    def get(self,request):
        logout(request)
        return redirect('shop:login')


class AddProduct(View):
    def post(self, request):
        form_instance=ProductForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:category')
        else:
            return render(request, 'addproduct.html', {'form':form_instance})

    def get(self, request):
        form_instance=ProductForm()
        context={'form':form_instance}
        return render(request, 'addproduct.html', context)


class AddCategory(View):
    def post(self, request):
        form_instance=CategoryForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:category')
        else:
            return render(request, 'addcategory.html', {'form':form_instance})

    def get(self, request):
        form_instance=CategoryForm()
        context={'form':form_instance}
        return render(request, 'addcategory.html', context)

class AddStock(View):
    def post(self, request,i):
        p=Product.objects.get(id=i)
        form_instance=StockForm(request.POST,instance=p)

        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:category')
        else:
            return render(request, 'addstock.html', {'form':form_instance})

    def get(self, request,i):
        p=Product.objects.get(id=i)
        form_instance=StockForm(instance=p)

        context={'form':form_instance}
        return render(request, 'addstock.html', context)