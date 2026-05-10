from rest_framework.decorators import api_view
from rest_framework.response import Response
from recruiter_app.models import JobDetail
from .serializers import JobSerializer

from django.contrib.auth.hashers import check_password
from candidate_app.models import Candidate
from rest_framework_simplejwt.tokens import RefreshToken

@api_view(['GET'])
def job_list(request):
    jobs = JobDetail.objects.all()
    serializer = JobSerializer(jobs, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def candidate_login_api(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = Candidate.objects.filter(username=username).first()

    if user and check_password(password, user.password):
        refresh = RefreshToken.for_user(user)

        return Response({
            "message": "Login successful",
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email
            }
        })
    else:
        return Response({"error": "Invalid credentials"}, status=400)