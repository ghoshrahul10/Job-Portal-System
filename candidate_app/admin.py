from django.contrib import admin
from .models import Candidate, CandidateDetail

admin.site.register(Candidate)
admin.site.register(CandidateDetail)