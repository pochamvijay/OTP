import random
from django.shortcuts import render, redirect
from django.core.mail import send_mail

def login_view(request):

    if request.method == 'POST':

        email = request.POST.get('email')

        otp = str(random.randint(1000, 9999))

        request.session['otp'] = otp
        request.session['email'] = email

        send_mail(
            'Your OTP Code',
            f'Your OTP is: {otp}',
            'pochamvijay2@gmail.com',
            [email],
            fail_silently=False,
        )

        return redirect('verify_otp')

    return render(request, 'app/login.html')


def verify_otp(request):

    if request.method == 'POST':

        user_otp = request.POST.get('user_otp')
        session_otp = request.session.get('otp')

        if user_otp == session_otp:
            return render(request, 'app/success.html')
        else:
            return render(
                request,
                'app/verify_otp.html',
                {'error': 'OTP Wrong ❌'}
            )

    return render(request, 'app/verify_otp.html')