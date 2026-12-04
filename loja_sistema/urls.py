from django.contrib import admin
from django.urls import path
from produtos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.produto_new, name='produto_new'),
    path('produtos/', views.produto_list, name='produto_list'),
    path('produtos/novo/', views.produto_new, name='produto_new_url'),
]
