from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from recruiter_app.models import Recruiter, RecruiterDetail, JobDetail, JobApplied
from django.contrib.auth.hashers import make_password, check_password


def homepage(request):
    return render(request, "recruiter_app/home.html")


def recruiter_portal(request):
    return render(request, "recruiter_app/portal.html")


def recruiter_signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        name = request.POST.get("fullname")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password")

        Recruiter.objects.create(
            username=username,
            name=name,
            email=email,
            phone=phone,
            password=make_password(password)
        )
        return redirect("recruiter_login")
    return render(request, "recruiter_app/signup.html")


def recruiter_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = Recruiter.objects.filter(username=username).first()

        if user:
            if check_password(password, user.password):
                request.session["recruiter_id"] = user.id
                request.session["recruiter_username"] = user.username
                request.session["recruiter_name"] = user.name
                request.session["recruiter_email"] = user.email
                request.session["recruiter_phone"] = user.phone
                return redirect("recruiter_dashboard")
            else:
                return render(request, "recruiter_app/login.html", {
                    "error": "Incorrect password"
                })
        else:
            return render(request, "recruiter_app/login.html", {
                "error": "User not found"
            })
    return render(request, "recruiter_app/login.html")

def recruiter_dashboard(request):
    if "recruiter_username" not in request.session:
        return redirect("recruiter_login")

    username = request.session.get("recruiter_name")
    return render(request, "recruiter_app/dashboard.html", {"username": username})


def recruiter_profile(request):
    if "recruiter_username" not in request.session:
        return redirect("recruiter_login")

    userid = request.session.get("recruiter_id")
    name = request.session.get("recruiter_name")
    email = request.session.get("recruiter_email")

    user = RecruiterDetail.objects.filter(user_id=userid).first()

    context = {
        "name": name,
        "email": email,
        "bio": user.bio if user else None,
        "address": user.address if user else None,
        "profile_pic": user.profile_pic if user else None,
    }

    return render(request, "recruiter_app/profile.html", context)


def recruiter_profile_update(request):
    if "recruiter_username" not in request.session:
        return redirect("recruiter_login")

    if request.method == "POST":
        bio = request.POST.get("bio")
        address = request.POST.get("address")
        city = request.POST.get("city")
        state = request.POST.get("state")
        image = request.FILES.get("image")

        recruiter_id = Recruiter.objects.get(id=request.session.get("recruiter_id"))

        RecruiterDetail.objects.update_or_create(
            user=recruiter_id,
            defaults={
                "bio": bio,
                "address": address,
                "city": city,
                "state": state,
                "profile_pic": image
            }
        )
        return redirect("recruiter_profile")

    return render(request, "recruiter_app/profile_update.html")


def job_details(request):
    if "recruiter_id" not in request.session:
        return redirect("recruiter_login")

    recruiter = Recruiter.objects.get(id=request.session.get("recruiter_id"))

    if request.method == "POST":
        JobDetail.objects.create(
            recruiter=recruiter,
            company_name=request.POST.get("company_name"),
            company_address=request.POST.get("company_address"),
            company_image=request.FILES.get("company_image"),

            job_role=request.POST.get("job_role"),
            job_decription=request.POST.get("job_description"),  # ⚠ spelling match
            skills_required=request.POST.get("skills"),

            salary_range=request.POST.get("salary"),
            experience_rqeuired=request.POST.get("experience"),
            qualifications=request.POST.get("qualification"),

            vacancy=request.POST.get("vacancy"),
            job_location=request.POST.get("location"),
            employment_type=request.POST.get("employment_type"),
            industry_type=request.POST.get("industry"),

            job_posted_on=request.POST.get("job_posted"),
            last_date=request.POST.get("last_date"),
            hiring_process=request.POST.get("hiring_process")
        )

        return redirect("recruiter_dashboard")

    return render(request, "recruiter_app/job_detail.html")


def applied_job(request):
    if "recruiter_username" not in request.session:
        return redirect("recruiter_login")

    jobs = JobApplied.objects.filter(recruiter=request.session.get("recruiter_id"))
    return render(request, "recruiter_app/applied_job.html", {"a": jobs})


def approve(request, id):
    if "recruiter_username" not in request.session:
        return redirect("recruiter_login")

    job = get_object_or_404(JobApplied, id=id)
    job.scheduled = True
    job.save()

    return redirect("recruiter_dashboard")


def recruiter_logout(request):
    request.session.flush()
    return redirect("recruiter_login")