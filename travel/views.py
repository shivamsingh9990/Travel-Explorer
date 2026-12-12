from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


# Home Page
def home(request):
    return render(request, 'travel/home.html')


# Login / Sign In Page
def login_view(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(request, username=username_or_email, password=password)

        if user is None and '@' in username_or_email:
            matched_user = User.objects.filter(email__iexact=username_or_email).first()
            if matched_user:
                user = authenticate(request, username=matched_user.username, password=password)

        if user is not None:
            login(request, user)
            if not request.POST.get('remember'):
                request.session.set_expiry(0)
            return redirect('home')

        messages.error(request, 'Invalid username/email or password.')

    return render(request, 'travel/login.html')


# Register Page
def register_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'travel/register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'That username is already taken.')
            return render(request, 'travel/register.html')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1,
            first_name=first_name,
            last_name=last_name,
        )
        messages.success(request, 'Registration successful! Please log in.')
        return redirect('login')

    return render(request, 'travel/register.html')


# Logout View
def logout_view(request):
    logout(request)
    return redirect('home')


# Destinations Page
def destinations(request):
    places = [
        {
            'name': 'Manali',
            'state': 'Himachal Pradesh',
            'description': 'Beautiful mountains and snow.',
        },
        {
            'name': 'Goa',
            'state': 'Goa',
            'description': 'Famous for beaches and nightlife.',
        },
        {
            'name': 'Jaipur',
            'state': 'Rajasthan',
            'description': 'Known for forts and palaces.',
        },
        {
            'name': 'Udaipur',
            'state': 'Rajasthan',
            'description': 'The beautiful city of lakes.',
        },
        {
            'name': 'Munnar',
            'state': 'Kerala',
            'description': 'Famous for green tea gardens.',
        },
    ]

    return render(request, 'travel/destinations.html', {'places': places})


# Packages Page
def packages(request):
    packages = [
        {
            'name': 'Manali Adventure',
            'duration': '4 Days',
            'price': '₹12,000',
        },
        {
            'name': 'Goa Holiday',
            'duration': '5 Days',
            'price': '₹15,000',
        },
        {
            'name': 'Rajasthan Tour',
            'duration': '6 Days',
            'price': '₹18,000',
        },
    ]

    return render(request, 'travel/packages.html', {'packages': packages})


# About Page
def about(request):
    return render(request, 'travel/about.html')


# Contact Page
def contact(request):
    if request.method == 'POST':
        messages.success(request, 'Thank you! Your message has been received.')
        return redirect('contact')

    return render(request, 'travel/contact.html')