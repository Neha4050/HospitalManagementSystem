from django.shortcuts import render

from django.shortcuts import redirect

from django.contrib import messages

from .forms import RegisterForm

from .models import UserProfile


def register(request):

    if request.method == 'POST':

        form = RegisterForm(

            request.POST
        )

        if form.is_valid():

            user = form.save(

                commit=False
            )

            password = form.cleaned_data['password']

            user.set_password(password)

            user.save()

            UserProfile.objects.create(

                user=user,

                role=form.cleaned_data['role']
            )

            messages.success(

                request,

                'Registration Successful'
            )

            return redirect('login')

    else:

        form = RegisterForm()

    return render(

        request,

        'accounts/register.html',

        {'form': form}
    )


def dashboard_redirect(request):

    profile = UserProfile.objects.get(

        user=request.user
    )

    if profile.role == 'DOCTOR':

        return redirect(

            'doctor_dashboard'
        )

    return redirect(

        'patient_dashboard'
    )