from django.urls import path
from . import views

urlpatterns = [
    path("",views.home),
    path("hello",views.hello),
    path("greet/<str:name>/",views.greet),
    path("index",views.indexpage),
    path("temp",views.templatesample),
    path ("loop",views.sampleloop),
    path ("condition",views.samplecondition),
    path ("register",views.register),
    path ("addprofile",views.addprofile),
    path ("product",views.productmain,name="product"),
    path ("product_create",views.addproduct,name="product_create"),
    path ("product_list",views.productlist,name="product_list"),
    path ("product_update/<int:id>",views.productedit,name="product_update"),
    path("product_delete/<int:id>", views.productdelete, name="product_delete"),
    path("task", views.taskview, name="task"),
    path('task_create', views.addtask, name='task_create'),
    path('task-toggle/<int:task_id>/', views.task_toggle, name='task_toggle'),
    path('task-delete/<int:task_id>/', views.task_delete, name='task_delete')
]
    
