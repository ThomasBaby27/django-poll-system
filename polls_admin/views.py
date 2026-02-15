from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from .forms import PollForm, OptionFormSet, PollStatusForm
from .models import Poll,Vote
from django.contrib import messages
from django.utils import timezone
from django.views.decorators.cache import never_cache



# this view for the admin login purpose
def admin_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        from user.models import User
        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_home')
        else:
            messages.error(request, "Invalid credentials or not admin")

    return render(request, 'admin_login.html')

# this view is for the admin home page if it logined successfully
@never_cache
@login_required
def admin_home(request):
    if not request.user.is_staff:
        return redirect('admin_login')

    polls = Poll.objects.all().order_by('-created_at')

    # Loop through polls and deactivate expired ones
    for poll in polls:
        poll.deactivate_if_expired()  # <-- ensures DB is updated

    # Refresh polls from DB after possible changes
    polls = Poll.objects.all().order_by('-created_at')

    return render(request, 'admin_home.html', {'polls': polls})

# this view is for the creating the poll by the admin
@never_cache
@login_required
def create_poll(request):
    if not request.user.is_staff:
        return redirect('admin_login')

    if request.method == 'POST':
        poll_form = PollForm(request.POST)
        option_formset = OptionFormSet(request.POST)
        if poll_form.is_valid() and option_formset.is_valid():
            poll = poll_form.save(commit=False)
            poll.created_by = request.user
            poll.save()
            option_formset.instance = poll
            option_formset.save()
            messages.success(request, "Poll created successfully!")
            return redirect('admin_home')
    else:
        poll_form = PollForm()
        option_formset = OptionFormSet()

    return render(request, 'create_poll.html', {
        'poll_form': poll_form,
        'option_formset': option_formset
    })
    
# this view for the editing the poll by the admin
@never_cache
@login_required
def edit_poll(request, poll_id):
    if not request.user.is_staff:
        return redirect('admin_login')

    poll = get_object_or_404(Poll, id=poll_id)

    if request.method == 'POST':
        poll_form = PollForm(request.POST, instance=poll)
        option_formset = OptionFormSet(request.POST, instance=poll)
        if poll_form.is_valid() and option_formset.is_valid():
            poll_form.save()
            option_formset.save()
            messages.success(request, "Poll updated successfully!")
            return redirect('admin_home')
    else:
        poll_form = PollForm(instance=poll)
        option_formset = OptionFormSet(instance=poll)

    return render(request, 'edit_poll.html', {
        'poll_form': poll_form,
        'option_formset': option_formset,
        'poll': poll
    })

# this view is for the listing the poll by the admin
@login_required
@never_cache
def poll_list(request):
    if not request.user.is_staff:
        return redirect('admin_login')

    polls = Poll.objects.all().order_by('-created_at')
    return render(request, 'poll_list.html', {'polls': polls})

# this view for showing the poll results to the admin
@never_cache
@login_required
def poll_results_admin(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)
    options = poll.options.all()

    results = []
    for option in options:
        count = Vote.objects.filter(poll=poll, option=option).count()
        results.append({'option': option.text, 'votes': count})

    return render(request, 'poll_results_admin.html', {
        'poll': poll,
        'results': results
    })
    
@never_cache
@login_required
def admin_logout(request):
    logout(request)
    return redirect('admin_login')
