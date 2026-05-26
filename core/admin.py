from django.contrib import admin

from .models import DonorProfile
from .models import BloodRequest
from .models import BloodAvailability
from .models import Hospital
from .models import BloodBank


admin.site.register(DonorProfile)

admin.site.register(BloodRequest)

admin.site.register(BloodAvailability)

admin.site.register(Hospital)

admin.site.register(BloodBank)