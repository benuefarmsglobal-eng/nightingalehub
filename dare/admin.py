from django.contrib import admin

# Register your models here.
from .models import Video,Profile,Post,Challenge,ChallengeAcceptance,Wallet,Transaction

admin.site.register(Video)
admin.site.register(Profile)
admin.site.register(Post)
admin.site.register(Challenge)
admin.site.register(ChallengeAcceptance)
admin.site.register(Wallet)
admin.site.register(Transaction)