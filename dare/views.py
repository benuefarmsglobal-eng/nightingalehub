import datetime
from multiprocessing import context
from urllib import request
from django.shortcuts import get_object_or_404, render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from django.core.mail import EmailMessage
from django.utils import timezone
from django.urls import reverse
from .models import Profile,Post,Challenge,ChallengeAcceptance,Wallet
from django.http import HttpResponse,JsonResponse
from .forms import VideoForm,PostForm,ProfilephotoForm, ChallengeForm,DepositForm,WithdrawForm,UserRegistrationForm,LoginForm
from .models import Video

# Create your views here.
def RegisterView(request):
     if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)
        if user_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()
            Profile.objects.create(user=user)
            return redirect('login')
     else:
        user_form = UserRegistrationForm()
     return render(request, 'dare/register.html', {'user_form': user_form})

def LoginView(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(username=cd['username'], password=cd['password'])
            if user is not None:
                if user.is_active:
                    login(request, user)
                    return redirect('feed')
                else:
                    return render(request, 'dare/login.html', {'form': form, 'error': 'Disabled account'})
            else:
                return render(request, 'dare/login.html', {'form': form, 'error': 'Invalid login'})
    else:
        form = LoginForm()
    return render(request, 'dare/login.html', {'form': form})


@login_required

def video_list(request):
    videos = Video.objects.all()
    return render(request, 'dare/video_list.html', {'videos': videos})

def video_detail(request ):
    
    return render(request, 'dare/video_details.html')
def main(request):
    return render(request,'dare/main.html')
def truth(request):
    return render(request,'dare/truth.html')
def save_video(request):
    if request.method=='Post':
        video_data=request.FILES['video']
        video_recording=Video(video_file=video_data)
        video_recording.save()
        return JsonResponse({'message':'video saved successfully'})
    return JsonResponse({'message':'invalid'})

@login_required
def profile(request, user_id=None):
    if user_id is None:
        user_id = request.user.id
    user = get_object_or_404(User, id=user_id)
    profile, created = Profile.objects.get_or_create(user=user)
    followers = profile.followers.all()
    following = profile.following.all()
    followers_count=profile.followers.count()
    following_count=profile.following.count()
    user_posts = Post.objects.filter(user=user)
    if request.method == 'POST':
        form = ProfilephotoForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfilephotoForm(instance=profile)
    
    # rest of your code
    return render(request, 'dare/profile.html', {'profile': profile, 'followers': followers, 'following':following,'followers_count':followers_count, 'following_count':following_count, 'user_posts':user_posts,'form':form, })

@login_required
def followers(request):
    user = request.user
    profile = Profile.objects.get(user=user)
    followers = profile.followers.all()
    return render(request, 'dare/followers.html', {'followers': followers})

@login_required
def following(request):

    user = request.user
    user_profile = Profile.objects.filter(user=user)[0]
    
    
    following = user_profile.following.all()
    
    return render(request, 'dare/following.html', {'user':user,'following': following,'profile':profile,'user_profile':user_profile })

@login_required
def follow(request, user_id):
    user_to_follow = get_object_or_404(User,id=user_id)
    profile_to_follow, created = Profile.objects.get_or_create(user=user_to_follow)
    current_user_profile, created = Profile.objects.get_or_create(user=request.user)
    current_user_profile.following.add(user_to_follow)
    profile_to_follow.following.add(request.user)
    return redirect('feed')

@login_required
def unfollow(request, username):
    user_to_unfollow = User.objects.get(username=username)
    profile = Profile.objects.get(user=request.user)
    profile.following.remove(user_to_unfollow)
    profile.objects.get(user=user_to_unfollow).following.remove(request.user)
    #user_to_unfollow.profile.followers.remove(request.user)
    return redirect('profile',user_id=user_to_unfollow.id)

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('feed')
    else:
        form = PostForm()
    return render(request, 'dare/create_post.html', {'form': form})

@login_required
def feed(request):
    user = request.user
    profile = Profile.objects.get(user=user)
    #profile = Profile.objects.get(user=user)
    following_ids = [user.id] + [u.id for u in user.followers.all()]
    posts = Post.objects.filter(user_id__in=following_ids).order_by('-created_at')
    user_posts = Post.objects.filter(user=user)
    user_to_follow = User.objects.exclude(id=user.id).exclude(id__in=user.profile.following.all())
    return render(request, 'dare/feed.html', {'posts': posts,'users_to_follow': user_to_follow, 'user_posts': user_posts,'profile':profile, })   

@login_required
def user_profile(request,user_id):
    user = get_object_or_404(User, id=user_id)
    profile = Profile.objects.get_or_create(user=user)[0]
    following = profile.following.all()
    following_count=profile.following.count()
    user_posts = Post.objects.filter(user=user)
    user_photo=Profile.objects.filter(user=user)[0]
    
    return render(request,'dare/user_profile.html', {'profile':profile, 'user':user,'user_posts': user_posts, 'following':following, 'following_count':following_count,'user_photo':user_photo })



@login_required
def create_challenge(request):
    if request.method == 'POST':
        form = ChallengeForm(request.POST)
        if form.is_valid():
            challenge = form.save(commit=False)
            challenge.creator = request.user
            wallet = Wallet.objects.get(user=request.user)
            if wallet.withdraw(challenge.amount):
                challenge.save()
                return redirect('challenges')
            else:
                 messages.error(request, "insufficient funds---fund wallet to create a dare")
                 return redirect('deposit')
        pass
    else:
        form = ChallengeForm()
    return render(request, 'dare/create_challenge.html', {'form': form})

@login_required
def accept_challenge(request, challenge_id):
    challenge = Challenge.objects.get(id=challenge_id)
    acceptance = ChallengeAcceptance.objects.create(challenge=challenge, acceptor=request.user)
    wallet = Wallet.objects.get(user=request.user)
    wallet.withdraw(challenge.amount)
    if challenge.acceptor:
     return HttpResponse("Challenge already accepted")
    if challenge.creator == request.user:
     return HttpResponse("You cannot accept your own challenge")
    challenge.acceptor = request.user
    
    challenge.save()
    try:
        wallet = wallet.objects.get(user=request.user)
    except wallet.DoesNotExist:
        Wallet = Wallet.objects.create(user=request.user)
    wallet.save()
    return render(request,'dare/challenge_acceptance.html', {'acceptance':acceptance, 'now':timezone.now()})

@login_required
def complete_challenge(request, challenge_id):
    challenge = Challenge.objects.get(id=challenge_id)
    acceptance = ChallengeAcceptance.objects.get(challenge=challenge, acceptor=request.user)
    acceptance.status = 'completed'
    acceptance.save()
    wallet = Wallet.objects.get(user=request.user)
    wallet.deposit(challenge.amount * 2)
    return redirect('challenges')

@login_required
def fail_challenge(request, challenge_id):
    challenge = Challenge.objects.get(id=challenge_id)
    acceptance = ChallengeAcceptance.objects.get(challenge=challenge, acceptor=request.user)
    acceptance.status = 'failed'
    acceptance.save()
    wallet = Wallet.objects.get(user=challenge.creator)
    wallet.deposit(challenge.amount * 2)
    return redirect('challenges')

@login_required
def challenges(request):
    
    challenges = Challenge.objects.all()
    for challenge in challenges:
        if challenge.acceptor:
            challenge.accepted = True
        else:
            challenge.accepted = False
    return render(request, 'dare/challenges.html', {'challenges': challenges})

@login_required
def wallet_view(request):
    wallet = Wallet.objects.get(user=request.user)
    return render(request, 'dare/wallet.html', {'wallet': wallet})

@login_required
def deposit_view(request):
    wallet = Wallet.objects.get(user=request.user)
    if request.method == 'POST':
        form = DepositForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.wallet = wallet
            transaction.save()
            wallet.balance += transaction.amount
            wallet.save()
            messages.success(request, "you just funded your wallet successfully")
            return redirect('wallet')
    else:
        form = DepositForm()
    return render(request, 'dare/deposit.html', {'form': form})

@login_required
def withdraw_view(request):
    wallet = Wallet.objects.get(user=request.user)
    if request.method == 'POST':
        form = WithdrawForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.wallet = wallet
            transaction.amount = -transaction.amount
            transaction.save()
            wallet.balance += transaction.amount
            wallet.save()
            messages.success(request, "withdrawal successful")
            return redirect('wallet')
    else:
        form = WithdrawForm()
    return render(request, 'dare/withdraw.html', {'form': form})

@login_required
def submit_challenge(request, acceptance_id):
    if request.method == 'POST':
        video = request.FILES.get('video')
        if video:
            challenge_acceptance = ChallengeAcceptance.objects.get(id=acceptance_id)
            Video.objects.create(video=video, challenge_acceptance=challenge_acceptance)
            return JsonResponse({'message': 'Video uploaded successfully'})
        else:
            return JsonResponse({'error': 'No video file provided'}, status=400)
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=405)

