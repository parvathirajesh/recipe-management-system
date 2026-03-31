from django.shortcuts import render, redirect

from django.views import View

from app1.forms import RegisterForm, LoginForm, AddRecipeForm,ReviewForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout

from app1.models import Recipe


# Create your views here.

class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class AdminHome(View):
    def get(self, request):
        return render(request, 'ahome.html')

class NormalHome(View):
    def get(self, request):
        return render(request, 'nhome.html')


class Login(View):
    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'login.html',context)
    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            u = data['username']
            p = data['password']
            user = authenticate(username=u, password=p)
            if user and user.is_superuser == True:
                login(request, user)
                return redirect('AHome')
            elif user:
                login(request, user)
                return redirect('NHome')
            else:
                messages.error(request, 'Username or password is incorrect')
                return redirect('Login')


class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('Login')

class Register(View):
    def get(self, request):
        form_instance = RegisterForm()
        context = {'form': form_instance}
        return render(request, 'register.html',context)

    def post(self, request):
        form_instance = RegisterForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('Login')


class ViewRecipe(View):
    def get(self, request):
        r = Recipe.objects.all()
        context = {'recipe': r}
        return render(request, 'view.html',context)

class AddRecipe(View):
    def get(self, request):
        form_instance = AddRecipeForm()
        context = {'form': form_instance}
        return render(request, 'add.html',context)
    def post(self, request):
        print(request.POST)
        print(request.FILES)
        form_instance = AddRecipeForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('View')

class DetailRecipe(View):
    def get(self, request,i):
        recipe = Recipe.objects.get(id=i)
        context = {'recipe': recipe}
        return render(request, 'detail.html',context)

class ReviewRecipe(View):
    def get(self, request,i):
        form_instance = ReviewForm()
        context = {'form': form_instance}
        return render(request, 'review.html',context)
    def post(self, request,i):
        form_instance = ReviewForm(request.POST)
        if form_instance.is_valid():
            recipe=form_instance.save(commit=False)
            u =request.user
            recipe.user = u
            r = Recipe.objects.get(id=i)
            recipe.recipe=r
            recipe.save()
        return redirect('View')
