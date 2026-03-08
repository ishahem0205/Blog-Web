from django.shortcuts import render,redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *
# Create your views here.


def homePage(request):
    data=PostModel.objects.all()
    return render(request, "master/home.html",{'data':data})


def SignupPage(request):
    form_data=SignupForm()
    if request.method=="POST":
        form_data=SignupForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('login')
    return render(request, "auth/signup.html",{'form_data':form_data})

def loginPage(request):
    form_data=LoginForm()
    if request.method=="POST":
        form_data=LoginForm(request, request.POST)
        if form_data.is_valid():
            user=form_data.get_user()
            login(request, user)
            return redirect('home')
    return render(request, "auth/login.html",{'form_data':form_data})


def logoutpage(request):
    logout(request)
    return redirect('home')

#crudd

@login_required
def CategoryPage(request):
    categories=CategoryModel.objects.all()
    return render(request, "category/category.html", {'categories':categories})


@login_required
def addCategoryPage(request):
    form_data=CategoryForm()
    if request.method=="POST":
        form_data=CategoryForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('category')
    return render(request, "master/form.html" ,{"form_data":form_data})


@login_required
def editCategoryPage(request, id):
    data=CategoryModel.objects.get(id=id)
    form_data=CategoryForm(instance=data)
    if request.method=="POST":
        form_data=CategoryForm(request.POST, instance=data)
        if form_data.is_valid():
            form_data.save()
            return redirect('category')
    return render(request, "master/form.html" ,{"form_data":form_data})


@login_required
def deleteCategoryPage(request, id):
    CategoryModel.objects.get(id=id).delete()
    return redirect('category')


#post


@login_required
def PostviewPage(request, id):
    post=PostModel.objects.get(id=id)
    comments = CommentModel.objects.filter(post=post)
    return render(request, "post/post.html", {'post':post,"comments":comments})


@login_required
def addpostPage(request):
    user=request.user
    form_data=PostForm()
    if request.method=="POST":
        form_data=PostForm(request.POST, request.FILES)
        if form_data.is_valid():
            form_data=form_data.save(commit=False)
            form_data.author=user
            form_data.save()
            return redirect('home')
    return render(request, "master/form.html" ,{"form_data":form_data})


@login_required
def editpostPage(request, id):
    data=PostModel.objects.get(id=id)
    form_data=PostForm(instance=data)
    if request.method=="POST":
        form_data=PostForm(request.POST,request.FILES, instance=data)
        if form_data.is_valid():
            form_data.save()
            return redirect('home')
    return render(request, "master/form.html" ,{"form_data":form_data})


@login_required
def deletePostPage(request, id):
    PostModel.objects.get(id=id).delete()
    return redirect('home')


#commment

# def commentPage(request):
#     comments=CommentModel.objects.all()
#     return render(request, "comment/comment.html",{'comments':comments})


@login_required
def addcommentpage(request, id):
    blog=PostModel.objects.get(id=id)
    user=request.user
    form_data=CommentForm()
    if request.method=="POST":
        form_data=CommentForm(request.POST)
        if form_data.is_valid():
            form_data=form_data.save(commit=False)
            form_data.author=user
            form_data.post=blog
            form_data.save()
            return redirect('post', id=id )
    return render(request, "master/form.html" ,{"form_data":form_data})

@login_required
def editcommentpage(request, id):
    data=CommentModel.objects.get(id=id)
    form_data=CommentForm(instance=data)
    if request.method=="POST":
        form_data=CommentForm(request.POST, instance=data)
        if form_data.is_valid():
            form_data.save()
            return redirect('post', id=id )
    return render(request, "master/form.html" ,{"form_data":form_data})

@login_required
def deletecommentpage(request, id):
    comment = CommentModel.objects.get(id=id)   # get the comment
    post_id = comment.post.id                     # get the parent post id

    # # Only author or admin can delete
    # if request.user == comment.author or request.user.is_superuser:
    comment.delete()

    return redirect('post', id=post_id)           # redirect to the correct post