from django.db import models      #This imports Django’s built-in models module


class blogInfo(models.Model):     
    title = models.CharField(max_length=200)
    content = models.TextField()
    


    def __str__(self):      
        return self.title
