from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        # Check if username already exists
        if User.objects.filter(username=username).exists():

            return render(
                request,
                'register.html',
                {
                    'error': 'Username already exists'
                }
            )

        # Create user
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, 'register.html')


def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        print("USERNAME =", username)
        print("PASSWORD =", password)

        user = authenticate(
            request,
            username=username,
            password=password
        )

        print("USER =", user)

        if user is not None:

            login(request, user)

            print("LOGIN SUCCESS")

            return redirect('/dashboard/')

        else:

            print("LOGIN FAILED")

            return render(
                request,
                'login.html',
                {
                    'error': 'Invalid Username or Password'
                }
            )

    return render(request, 'login.html')

def user_logout(request):

    logout(request)

    return redirect('login')