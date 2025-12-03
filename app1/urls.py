from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('home/', views.home, name='home'),  # FIXED
    path('create/', views.create_stud, name='create_stud'),
    path('students/', views.stud_list, name='stud_list'),  # FIXED
    path('students/update/<int:id>/', views.update_stud, name='update_stud'),
    path('students/delete/<int:id>/', views.delete_stud, name='delete_stud'),
]
