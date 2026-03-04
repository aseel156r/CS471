from django.urls import path
from . import views
urlpatterns = [
 #path('', views.index , name='index'),
 #path('index2/<val1>/', views.index2, name='index2'),
 #path('<int:bookId>/', views.viewbook , name = 'viewbook'),

path('', views.index, name= "books.index"), 
path('list_book/', views.list_books, name= "books.list_book"), 
path('<int:bookId>/', views.viewbook, name="books.view_one_book"), 
path('aboutus/', views.aboutus, name="books.aboutus"), 
]