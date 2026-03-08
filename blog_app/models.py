from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class BlogUserModel(AbstractUser):
    ROLE=[
        ('Author','Author'),
        ('Viewer','Viewer'),
    ]
    role=models.CharField(max_length=100, null=True, choices=ROLE)


    def __str__(self):
        return self.username
    

class CategoryModel(models.Model):
    name=models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.name

class PostModel(models.Model):
    image=models.ImageField(null=True, upload_to="pics")
    title=models.CharField(max_length=100, null=True)
    description=models.CharField(max_length=100, null=True)
    content=models.TextField(null=True)
    category=models.ForeignKey(CategoryModel, on_delete=models.CASCADE, null=True)
    published_date=models.DateField(auto_now_add=True)
    author=models.ForeignKey(BlogUserModel, on_delete=models.CASCADE, related_name="user", null=True)

    def __str__(self):
        return self.title
    
class CommentModel(models.Model):
    post=models.ForeignKey(PostModel, on_delete=models.CASCADE, null=True)
    author=models.ForeignKey(BlogUserModel, on_delete=models.CASCADE, null=True)
    content=models.CharField(max_length=200, null=True)
    created_at=models.DateField(auto_now=True)


    def __str__(self):
        return self.post.title