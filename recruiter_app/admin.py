from django.contrib import admin
from .models import Recruiter, RecruiterDetail, JobDetail, JobApplied

admin.site.register(Recruiter)
admin.site.register(RecruiterDetail)
admin.site.register(JobDetail)
admin.site.register(JobApplied)