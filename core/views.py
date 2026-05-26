from .models import Hospital
from .models import BloodBank
from django.contrib.auth import logout
from django.shortcuts import render, redirect

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

from .models import (
    BloodRequest,
    DonorProfile,
    BloodAvailability
)




def home(request):

    blood_group = request.GET.get('blood_group')

    district = request.GET.get('district')


    blood_banks = BloodBank.objects.all()

    hospitals = Hospital.objects.all()


    if blood_group:

        blood_banks = blood_banks.filter(
            blood_group=blood_group
        )


    if district:

        blood_banks = blood_banks.filter(
            district__icontains=district
        )

        hospitals = hospitals.filter(
            district__icontains=district
        )


    donors = DonorProfile.objects.filter(
        is_verified=True
    )

    blood_requests = BloodRequest.objects.filter(
        is_approved=True
    ).order_by('-created_at')[:6]


    context = {

        'donors': donors,

        'blood_requests': blood_requests,

        'blood_banks': blood_banks,

        'hospitals': hospitals,

    }


    return render(
        request,
        'index.html',
        context
    )




def donor_register(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name')

        email = request.POST.get('email')

        phone = request.POST.get('phone')

        blood_group = request.POST.get('blood_group')

        district = request.POST.get('district')

        donation_type = request.POST.get('donation_type')

        last_donation_date = request.POST.get(
            'last_donation_date'
        )

        password = request.POST.get('password')

        blood_report = request.FILES.get(
            'blood_report'
        )


        user = User.objects.create_user(

            username=email,

            email=email,

            password=password,

            first_name=full_name

        )


        DonorProfile.objects.create(

            user=user,

            phone=phone,

            blood_group=blood_group,

            district=district,

            donation_type=donation_type,

            last_donation_date=last_donation_date,

            blood_report=blood_report

        )

        return redirect('donor_login')


    return render(
        request,
        'auth/donor_register.html'
    )




def donor_login(request):

    if request.method == 'POST':

        email = request.POST.get('email')

        password = request.POST.get('password')

        user = authenticate(

            username=email,

            password=password

        )

        if user is not None:

            login(request, user)

            return redirect(
                'donor_dashboard'
            )


    return render(
        request,
        'auth/donor_login.html'
    )




def blood_request(request):

    if request.method == 'POST':

        patient_name = request.POST.get(
            'patient_name'
        )

        blood_group = request.POST.get(
            'blood_group'
        )

        hospital_name = request.POST.get(
            'hospital_name'
        )

        district = request.POST.get(
            'district'
        )

        urgency = request.POST.get(
            'urgency'
        )

        contact_number = request.POST.get(
            'contact_number'
        )

        additional_info = request.POST.get(
            'additional_info'
        )


        BloodRequest.objects.create(

            patient_name=patient_name,

            blood_group=blood_group,

            hospital_name=hospital_name,

            district=district,

            urgency=urgency,

            contact_number=contact_number,

            additional_info=additional_info

        )

        return redirect('home')


    return render(
        request,
        'auth/blood_request.html'
    )




def admin_login(request):

    return render(
        request,
        'auth/admin_login.html'
    )




def compatibility(request):

    return render(
        request,
        'compatibility.html'
    )




def emergency(request):

    return render(
        request,
        'emergency.html'
    )




def hospitals(request):

    return render(
        request,
        'hospitals.html'
    )




def plasma(request):

    plasma_donors = DonorProfile.objects.filter(

        donation_type__in=['Plasma', 'Both'],

        is_plasma_verified=True

    )

    return render(

        request,

        'plasma.html',

        {

            'plasma_donors': plasma_donors

        }

    )




def donor_dashboard(request):

    donor = DonorProfile.objects.get(
        user=request.user
    )

    matching_requests = BloodRequest.objects.filter(

        blood_group=donor.blood_group,

        is_approved=True

    ).order_by('-created_at')[:5]


    latest_request = BloodRequest.objects.order_by(
        '-created_at'
    ).first()


    total_donations = 5


    return render(

        request,

        'auth/donor_dashboard.html',

        {

            'donor': donor,

            'matching_requests': matching_requests,

            'latest_request': latest_request,

            'total_donations': total_donations

        }

    )




def toggle_availability(request):

    donor = DonorProfile.objects.get(
        user=request.user
    )

    donor.is_available = not donor.is_available

    donor.save()

    return redirect('donor_dashboard')


def donor_logout(request):

    logout(request)

    return redirect('home')




def user_login(request):

    if request.method == 'POST':

        email = request.POST.get('email')

        password = request.POST.get('password')

        user = authenticate(

            username=email,

            password=password

        )

        if user is not None:

            login(request, user)

            return redirect(
                'user_dashboard'
            )

    return render(

        request,

        'auth/user_login.html'

    )




def user_dashboard(request):

    total_donors = DonorProfile.objects.filter(
        is_verified=True
    ).count()


    total_plasma = DonorProfile.objects.filter(

        donation_type__in=['Plasma', 'Both'],

        is_plasma_verified=True

    ).count()


    total_requests = BloodRequest.objects.filter(
        is_approved=True
    ).count()
    latest_request = BloodRequest.objects.order_by(
        '-created_at'
    ).first()


    blood_results = None


    selected_group = request.GET.get(
        'blood_group'
    )

    selected_district = request.GET.get(
        'district'
    )


    if selected_group and selected_district:

        blood_results = BloodAvailability.objects.filter(

            blood_group=selected_group,

            district__icontains=selected_district

        )


    return render(

        request,

        'auth/user_dashboard.html',

        {

            'total_donors': total_donors,

            'total_plasma': total_plasma,

            'total_requests': total_requests,
            
            'latest_request': latest_request,

            'blood_results': blood_results

        }

    )
def available_donors(request):

    donors = DonorProfile.objects.filter(
        is_verified=True,
        is_available=True
    )

    blood_group = request.GET.get(
        'blood_group'
    )

    district = request.GET.get(
        'district'
    )


    if blood_group:

        donors = donors.filter(
            blood_group=blood_group
        )


    if district:

        donors = donors.filter(
            district__icontains=district
        )


    return render(

        request,

        'available_donors.html',

        {

            'donors': donors

        }

    )
def user_register(request):

    if request.method == 'POST':

        full_name = request.POST.get(
            'full_name'
        )

        email = request.POST.get(
            'email'
        )

        password = request.POST.get(
            'password'
        )


        if User.objects.filter(
            username=email
        ).exists():

            return redirect(
                'user_register'
            )


        user = User.objects.create_user(

            username=email,

            email=email,

            password=password,

            first_name=full_name

        )


        login(request, user)

        return redirect(
            'user_dashboard'
        )


    return render(

        request,

        'auth/user_register.html'

    )