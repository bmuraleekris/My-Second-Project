from django.contrib import admin
from .models import Post, userRegistration, Profile,Products, Task
# Register your models here.


class PostAdmin(admin.ModelAdmin):
    list_display=('title','content','published_date')
    search_fields=('title',)
    list_filter=('published_date',)
  
class userRegistrationAdmin(admin.ModelAdmin):
    list_display=('username','email')

class ProfileAdmin(admin.ModelAdmin):
    list_display=('name','profile_picture')

class ProductAdmin(admin.ModelAdmin):
    list_display=('name',)

class TaskmanagerAdmin(admin.ModelAdmin):
    list_display=('title',)
    


admin.site.register(Post,PostAdmin)
admin.site.register(userRegistration,userRegistrationAdmin)
admin.site.register(Profile,ProfileAdmin)
admin.site.register(Products,ProductAdmin)
admin.site.register(Task,TaskmanagerAdmin)

