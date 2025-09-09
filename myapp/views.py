from django.shortcuts import render,redirect,get_object_or_404
from .models import Post

def home(request):
    return render(request, 'home.html')

def get_posts(request):
    posts = Post.objects.all()
    return render(request, 'list.html', {'posts':posts})

def add(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        desc = request.POST.get('description')
        Post.objects.create(title=title, description=desc)
        return redirect('get')

    return render(request, 'add.html')

def delete(request,id):
    post = get_object_or_404(Post,id=id)
    post.delete()
    return redirect('get')

def update(request,id):
    post = get_object_or_404(Post,id=id)
    if request.method == 'POST':
        post.title=request.POST.get('title')
        post.description=request.POST.get('description')
        post.save()
        return redirect('get')
    return render(request, 'add.html')

def get_by_id(request,id):
    post = get_object_or_404(Post,id=id)
    return render(request,'get_by_id.html',{'post':post})



