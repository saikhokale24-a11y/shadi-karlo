from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q

from .models import Profile, Interest, Favourite
from .forms import RegisterForm, ProfileForm


def home(request):
    profiles = Profile.objects.exclude(
        user=request.user
    ) if request.user.is_authenticated else Profile.objects.all()

    profiles = profiles.order_by('-created_at')[:8]

    return render(request, 'matrimony/home.html', {
        'profiles': profiles
    })


def register(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            Profile.objects.create(
                user=user,
                gender=form.cleaned_data['gender'],
                age=form.cleaned_data['age'],
                city=form.cleaned_data['city']
            )

            login(request, user)

            return redirect('edit_profile')

    else:
        form = RegisterForm()

    return render(request, 'matrimony/register.html', {
        'form': form
    })


@login_required
def profile(request, username):

    member = get_object_or_404(User, username=username)
    member_profile = get_object_or_404(Profile, user=member)

    interest_sent = Interest.objects.filter(
        sender=request.user,
        receiver=member
    ).exists()

    is_favourite = Favourite.objects.filter(
        user=request.user,
        favourite_user=member
    ).exists()

    return render(request, 'matrimony/profile.html', {
        'member': member,
        'profile': member_profile,
        'interest_sent': interest_sent,
        'is_favourite': is_favourite
    })


@login_required
def edit_profile(request):

    member_profile = get_object_or_404(
        Profile,
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=member_profile
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated!')
            return redirect('profile', username=request.user.username)

    else:
        form = ProfileForm(instance=member_profile)

    return render(request, 'matrimony/edit_profile.html', {
        'form': form
    })


@login_required
def search(request):

    profiles = Profile.objects.exclude(user=request.user)

    gender = request.GET.get('gender')
    city = request.GET.get('city')
    religion = request.GET.get('religion')
    education = request.GET.get('education')
    min_age = request.GET.get('min_age')
    max_age = request.GET.get('max_age')

    if gender in ['Male', 'Female']:
        profiles = profiles.filter(gender=gender)

    if city:
        profiles = profiles.filter(city__icontains=city)

    if religion:
        profiles = profiles.filter(religion__icontains=religion)

    if education:
        profiles = profiles.filter(education__icontains=education)

    if min_age:
        try:
            profiles = profiles.filter(age__gte=int(min_age))
        except ValueError:
            pass

    if max_age:
        try:
            profiles = profiles.filter(age__lte=int(max_age))
        except ValueError:
            pass

    return render(request, 'matrimony/search.html', {
        'profiles': profiles,
        'gender': gender,
        'city': city,
        'religion': religion,
        'education': education,
        'min_age': min_age,
        'max_age': max_age
    })


@login_required
def send_interest(request, user_id):

    if request.method != 'POST':
        return redirect('search')

    receiver = get_object_or_404(User, id=user_id)

    if receiver == request.user:
        messages.error(request, "You cannot send interest to yourself.")
        return redirect('search')

    if not hasattr(receiver, 'profile'):
        messages.error(request, "This profile is unavailable.")
        return redirect('search')

    interest, created = Interest.objects.get_or_create(
        sender=request.user,
        receiver=receiver
    )

    if created:
        messages.success(request, 'Interest request sent!')
    else:
        messages.info(request, 'You already sent an interest request.')

    return redirect('profile', username=receiver.username)


@login_required
def interests(request):

    received = Interest.objects.filter(
        receiver=request.user
    ).select_related('sender')

    sent = Interest.objects.filter(
        sender=request.user
    ).select_related('receiver')

    return render(request, 'matrimony/interests.html', {
        'received': received,
        'sent': sent
    })


@login_required
def respond_interest(request, interest_id, action):

    if request.method != 'POST':
        return redirect('interests')

    interest = get_object_or_404(
        Interest,
        id=interest_id,
        receiver=request.user
    )

    if action == 'accept':
        interest.status = 'Accepted'

    elif action == 'reject':
        interest.status = 'Rejected'

    else:
        return redirect('interests')

    interest.save()

    messages.success(request, 'Interest updated.')

    return redirect('interests')


@login_required
def toggle_favourite(request, user_id):

    if request.method != 'POST':
        return redirect('search')

    favourite_user = get_object_or_404(User, id=user_id)

    if favourite_user == request.user:
        return redirect('search')

    if not hasattr(favourite_user, 'profile'):
        return redirect('search')

    favourite, created = Favourite.objects.get_or_create(
        user=request.user,
        favourite_user=favourite_user
    )

    if not created:
        favourite.delete()

    return redirect('profile', username=favourite_user.username)
