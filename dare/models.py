from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from datetime import datetime,timedelta
import os

from django.contrib.auth.models import User,AbstractUser



class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    followers = models.ManyToManyField(User, related_name='following', blank=True)
    following = models.ManyToManyField(User, related_name='followers', blank=True)
    profile_pics=models.ImageField(null=True,blank=True,upload_to='images/')
    facebook_link = models.CharField(max_length=200,null=True,blank=True)
    whatsApp_link = models.CharField(max_length=200,null=True,blank=True)
    tiktok_link = models.CharField(max_length=200,null=True,blank=True)
    instagram_link= models.CharField(max_length=200,null=True,blank=True)
    
    def _str_(self):
        return self.user.username
# Create your models here.
class Post(models.Model):
     user = models.ForeignKey(User, on_delete=models.CASCADE)
     content = models.TextField()
     created_at = models.DateTimeField(auto_now_add=True)

     def _str_(self):
        return self.content
    
    
class Challenge(models.Model):
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_challenges')
    acceptor = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True, related_name='challenge_acceptor')
    title = models.CharField(max_length=255)
    description = models.TextField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True,blank=True)
    duration =models.IntegerField(null=True,blank=True)

class ChallengeAcceptance(models.Model):
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name='acceptances')
    acceptor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='accepted_challenges')
    status = models.CharField(max_length=10, choices=[('pending', 'Pending'), ('completed', 'Completed'), ('failed', 'Failed')], default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    start_time = models.DateTimeField(null=True,blank=True)
    end_time = models.DateTimeField(null=True,blank=True)
    video = models.FileField(upload_to='videos/',null=True,blank=True)
    is_completed = models.BooleanField(default=False)
    
    
    def __str__(self):
        return f"{self.challenge.description}- for {self.challenge.amount}- accepted by user {self.acceptor.username}"
    
class Video(models.Model):
    challenge_acceptance = models.ForeignKey(ChallengeAcceptance, on_delete=models.CASCADE,null=True,blank=True, related_name='challenge_videos')
    video =models.FileField(upload_to='videos/', null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True,null=True,blank=True)
    
    def _str_(self):
        return self.challenge_acceptance

class Wallet(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    
    


    def deposit(self, amount):
        self.balance += amount
        self.save()

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            self.save()
            return True
        return False
    
class Transaction(models.Model):
    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    

