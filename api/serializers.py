from rest_framework import serializers
from recruiter_app.models import JobDetail

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobDetail
        fields = '__all__'