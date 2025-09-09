from django.urls import path
from .views import home,get_posts,add,delete,update,get_by_id

urlpatterns = [
    path('home/',home,name='home'),
    path('get/',get_posts,name='get'),
    path('add/',add,name='add'),
    path('delete/<int:id>',delete,name='delete'),
    path('update/<int:id>',update,name='update'),
    path('get/<int:id>',get_by_id,name='get_id')
]