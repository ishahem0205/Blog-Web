from django.urls import path
from .views import *
urlpatterns = [
    path('',homePage, name='home'),
    path('login/',loginPage, name='login'),
    path('signup/',SignupPage, name='signup'),
    path('logout/',logoutpage, name='logout'),

    path('category/', CategoryPage, name="category"),
    path('add_category/', addCategoryPage, name="addcategory"),
    path('edit_category/<int:id>/', editCategoryPage, name="editcategory"),
    path('delete_category/<int:id>/', deleteCategoryPage, name="deletecategory"),

    path('post/<int:id>/', PostviewPage, name="post"),
    path('add_post/', addpostPage, name="addpost"),
    path('edit_post/<int:id>/', editpostPage, name="editpost"),
    path('delete_post/<int:id>/', deletePostPage, name="deletepost"),

    # path('comment/', commentPage, name="comment"),
    path('add_comment/<int:id>/', addcommentpage, name="addcomment"),
    path('edit_comment/<int:id>/', editcommentpage, name="editcomment"),
    path('delete_comment/<int:id>/', deletecommentpage, name="deletecomment"),
   
]