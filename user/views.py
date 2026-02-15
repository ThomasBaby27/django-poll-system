from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from polls_admin.models import Poll, Option, Vote
from .models import User
from django.views.decorators.cache import never_cache


# this view for the user login 
def user_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        # Authenticate using email
        from user.models import User
        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

        if user is not None:
            if user.is_verified:
                login(request, user)
                return redirect('user_home')
            else:
                messages.error(request, "User not verified.")
        else:
            messages.error(request, "Invalid credentials.")

    return render(request, 'login.html')


# this view for the showing the histroy of votting
@never_cache
@login_required
def vote_history(request):
    user_votes = Vote.objects.filter(user=request.user).order_by('-voted_at')
    return render(request, 'vote_history.html', {'user_votes': user_votes})

# this view for the sign up the user
def user_signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                phone=phone,
                password=password,
                is_verified=True  # Set True for now, can implement OTP later
            )
            messages.success(request, "Signup successful. You can now login.")
            return redirect('user_login')

    return render(request, 'signup.html')


# this view for the showing the details of the home page of user
@never_cache
@login_required
def user_home(request):
    # Handle vote submission
    if request.method == 'POST':
        poll_id = request.POST.get('poll_id')
        option_id = request.POST.get('option_id')
        if poll_id and option_id:
            poll = get_object_or_404(Poll, id=poll_id)
            option = get_object_or_404(Option, id=option_id, poll=poll)

            # Only save if user hasn't voted yet
            if not Vote.objects.filter(user=request.user, poll=poll).exists():
                Vote.objects.create(user=request.user, poll=poll, option=option)
        return redirect('user_home')  # redirect to avoid resubmitting on reload

    # Existing code to display polls
    polls = Poll.objects.filter(is_active=True).order_by('-expiry_date')
    voted_poll_ids = Vote.objects.filter(user=request.user).values_list('poll_id', flat=True)
    user_votes = Vote.objects.filter(user=request.user)

    context = {
        'polls': polls,
        'voted_poll_ids': voted_poll_ids,
        'user_votes': user_votes
    }
    return render(request, 'home.html', context)


# this view for showing the poll results of user
@never_cache
@login_required
def poll_results(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)
    
    options = poll.options.all()
    results = []
    for option in options:
        count = Vote.objects.filter(poll=poll, option=option).count()
        results.append({'option': option.text, 'votes': count})

    return render(request, 'poll_results.html', {
        'poll': poll,
        'results': results
    })

@never_cache
@login_required
def user_logout(request):
    logout(request)
    return redirect('user_login')