from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import PostForm

from .models import Post

#Home Page
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    
    return render(request, 'home.html', {
        'posts': posts
    })
    

#Blog Detail Page
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    return render(request, 'post_detail.html', {
        'post': post
    })


#Register
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = UserCreationForm()
    
    return render(request, 'auth/register.html', {
        'form': form
    })
    

#Login
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
            return redirect('/')
    else:
        form = AuthenticationForm()
    
    return render(request, 'auth/login.html', {
        'form': form
    })
    
    
#Logout
def logout_view(request):
    logout(request)
    
    return redirect('/')


@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            
            return redirect('/')
    else:
        form = PostForm()
    
    return render(request, 'create_post.html', {
        'form': form
    })
    

