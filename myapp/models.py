from django.db import models

# Create your models here.

# A model for seeing through admin page
class Post (models.Model):
    title=models.CharField(max_length=200)
    content=models.TextField()
    published_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return  f" {self.title} ---- { self.published_date}"
    
# A model through registration forms are generated 
    
class userRegistration(models.Model):
    username=models.CharField(max_length=100)
    email=models.EmailField()
    password=models.CharField(max_length=100)

    def __str__(self):
        return f"{self.username}"
    
class Profile(models.Model):
    name=models.CharField(max_length=100)
    profile_picture=models.ImageField(upload_to='profile_pics')
    
class Products(models.Model):
    name=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    description=models.TextField(blank=True,null=True)
    createdat=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}"
    
class Task(models.Model):
    title=models.CharField(max_length=300)
    details = models.TextField(null=True, blank=True) # Adding this now
    is_completed=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"