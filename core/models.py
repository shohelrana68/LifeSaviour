from django.db import models
from django.contrib.auth.models import User



class DonorProfile(models.Model):

    BLOOD_GROUPS = [

        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),

    ]


    DONATION_TYPES = [

        ('Blood', 'Blood'),

        ('Plasma', 'Plasma'),

        ('Both', 'Both'),

    ]


    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    phone = models.CharField(
        max_length=20
    )

    blood_group = models.CharField(
        max_length=5,
        choices=BLOOD_GROUPS
    )

    district = models.CharField(
        max_length=100
    )

    last_donation_date = models.DateField()

    blood_report = models.FileField(
        upload_to='blood_reports/'
    )

    donation_type = models.CharField(
        max_length=20,
        choices=DONATION_TYPES,
        default='Blood'
    )

    is_verified = models.BooleanField(
        default=False
    )

    is_plasma_verified = models.BooleanField(
        default=False
    )

    is_available = models.BooleanField(
        default=True
    )

    status = models.CharField(
        max_length=50,
        default='Available'
    )

    def __str__(self):

        return self.user.username





class BloodRequest(models.Model):

    BLOOD_GROUPS = [

        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),

    ]


    URGENCY_LEVELS = [

        ('Urgent', 'Urgent'),

        ('Critical', 'Critical'),

        ('Emergency', 'Emergency'),

    ]


    patient_name = models.CharField(
        max_length=100
    )

    blood_group = models.CharField(
        max_length=5,
        choices=BLOOD_GROUPS
    )

    hospital_name = models.CharField(
        max_length=200
    )

    district = models.CharField(
        max_length=100
    )

    urgency = models.CharField(
        max_length=20,
        choices=URGENCY_LEVELS
    )

    contact_number = models.CharField(
        max_length=20
    )

    additional_info = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    is_approved = models.BooleanField(
        default=False
    )

    def __str__(self):

        return f"{self.patient_name} - {self.blood_group}"





class Hospital(models.Model):

    name = models.CharField(
        max_length=200
    )

    district = models.CharField(
        max_length=100
    )

    phone = models.CharField(
        max_length=20
    )

    address = models.TextField()

    emergency = models.BooleanField(
        default=True
    )

    def __str__(self):

        return self.name





class BloodBank(models.Model):

    hospital_name = models.CharField(
        max_length=200
    )

    blood_group = models.CharField(
        max_length=10
    )

    district = models.CharField(
        max_length=100
    )

    available_bags = models.IntegerField(
        default=0
    )

    phone = models.CharField(
        max_length=20
    )

    def __str__(self):

        return self.hospital_name





class BloodAvailability(models.Model):

    BLOOD_GROUPS = [

        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),

    ]


    hospital_name = models.CharField(
        max_length=200
    )

    district = models.CharField(
        max_length=100
    )

    blood_group = models.CharField(
        max_length=10,
        choices=BLOOD_GROUPS
    )

    available_bags = models.IntegerField(
        default=0
    )

    last_updated = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):

        return f"{self.hospital_name} - {self.blood_group}"