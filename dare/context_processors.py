from .models import ChallengeAcceptance

def acceptance(request):
    if request.user.is_authenticated:
        try:
            acceptance = ChallengeAcceptance.objects.filter(acceptor=request.user)
        except ChallengeAcceptance.DoesNotExist:
            acceptance = None
    else:
        acceptance = None
    return {'acceptance': acceptance}