from django.shortcuts import render, redirect
from django.views.decorators.cache import never_cache
from django.contrib.auth.hashers import make_password, check_password

from candidate_app.models import Candidate, CandidateDetail
from recruiter_app.models import JobDetail, Recruiter, JobApplied


# ================= PORTAL =================
def candidate_portal(request):
    return render(request, "candidate_app/portal.html")


# ================= SIGNUP =================
def candidate_signup(request):
    if request.method == "POST":
        username = request.POST.get("username")

        if Candidate.objects.filter(username=username).exists():
            return render(request, "candidate_app/signup.html", {
                "error": "Username already exists"
            })

        Candidate.objects.create(
            username=username,
            name=request.POST.get("fullname"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            password=make_password(request.POST.get("password"))
        )

        return redirect("candidate_login")

    return render(request, "candidate_app/signup.html")


# ================= LOGIN =================
@never_cache
def candidate_login(request):
    if request.method == "POST":
        user = Candidate.objects.filter(username=request.POST.get("username")).first()

        if user and check_password(request.POST.get("password"), user.password):
            request.session["candidate_id"] = user.id
            request.session["candidate_name"] = user.name
            return redirect("candidate_dashboard")

        else:
            return render(request, "candidate_app/login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "candidate_app/login.html")


# ================= DASHBOARD =================
@never_cache
def candidate_dashboard(request):
    if "candidate_id" not in request.session:
        return redirect("candidate_login")

    jobs = JobDetail.objects.all().order_by("-id")  # latest first

    return render(request, "candidate_app/dashboard.html", {
        "a": jobs,   # ⚠ keep "a" because your HTML uses it
        "username": request.session.get("candidate_name")
    })


# ================= PROFILE =================
@never_cache
def candidate_profile(request):
    if "candidate_id" not in request.session:
        return redirect("candidate_login")

    user = Candidate.objects.get(id=request.session["candidate_id"])
    detail = CandidateDetail.objects.filter(user=user).first()

    return render(request, "candidate_app/profile.html", {
        "name": user.name,
        "email": user.email,
        "bio": detail.bio if detail else "",
        "address": detail.address if detail else "",
        "profile_pic": detail.profile_pic if detail else None
    })


# ================= PROFILE UPDATE =================
@never_cache
def candidate_profile_update(request):
    if "candidate_id" not in request.session:
        return redirect("candidate_login")

    user = Candidate.objects.get(id=request.session["candidate_id"])
    detail, created = CandidateDetail.objects.get_or_create(user=user)

    if request.method == "POST":
        detail.bio = request.POST.get("bio")
        detail.address = request.POST.get("address")
        detail.city = request.POST.get("city")
        detail.state = request.POST.get("state")

        if request.FILES.get("image"):
            detail.profile_pic = request.FILES.get("image")

        detail.save()
        return redirect("candidate_profile")

    return render(request, "candidate_app/profile_update.html")


# ================= VIEW JOB DETAIL =================
@never_cache
def view_detail(request, id):
    job = JobDetail.objects.get(id=id)
    recruiter = job.recruiter
    recruiter_detail = getattr(recruiter, "recruiterdetail", None)

    return render(request, "candidate_app/view_detail.html", {
        "job": job,
        "recruiter": recruiter,
        "recruiter_detail": recruiter_detail
    })


# ================= APPLY JOB =================
@never_cache
def apply_job(request, id):
    if "candidate_id" not in request.session:
        return redirect("candidate_login")

    job = JobDetail.objects.get(id=id)
    user = Candidate.objects.get(id=request.session["candidate_id"])

    JobApplied.objects.create(
        user=user,
        job_detail=job
    )

    return redirect("candidate_dashboard")


# ================= RESULT =================
@never_cache
def scheduled(request):
    if "candidate_id" not in request.session:
        return redirect("candidate_login")

    user = Candidate.objects.get(id=request.session["candidate_id"])
    applications = JobApplied.objects.filter(user=user)

    return render(request, "candidate_app/result.html", {
        "user": applications
    })


# ================= LOGOUT =================
@never_cache
def candidate_logout(request):
    request.session.flush()
    return redirect("candidate_login")