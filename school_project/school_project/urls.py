"""
URL configuration for school_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from school_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('index/',views.index),
    path('login/',views.log_in, name='log_in'),
    path('logout/',views.log_out),
    path('sign_up/',views.sign_up),
    path('admini/',views.admin),
    path('depart/',views.depart),
    path('view_dept/',views.view_depart),
    path('add_dept/',views.add_depart),
    path('del_dept/<int:id>/',views.remove_depart),
    path('admin_teach/',views.admin_teach, name='admin_teach'),
    path('admin_view_teach/',views.admin_view_teach),
    path('admin_add_teach/',views.admin_add_teach, name='admin_add_teach'),
    path('approve_teach/<int:id>/', views.approve_teach),
    path('admin_stud/',views.admin_stud, name='admin_stud'),
    path('admin_view_stud/',views.admin_view_stud),
    path('admin_add_stud/',views.admin_add_stud, name='admin_add_stud'),
    path('approve_stud/<int:id>/', views.approve_stud),
    path('student/',views.student),
    path('stud_view/',views.stud_view, name='stud_view'),
    path('stud_edit/', views.stud_edit),
    path('stud_update/<int:ids>/',views.stud_update, name='stud_update'),
    path('teacher/',views.teacher),
    path('teach_view/', views.teach_view, name='teach_view'),
    path('teach_edit/', views.teach_edit),
    path('teach_update/<int:ids>/',views.teach_update, name='teach_update'),
    path('teach_view_stud/', views.teach_view_stud)


]
