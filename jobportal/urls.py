from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from recruiter_app.views import (
    homepage,
    recruiter_portal,
    recruiter_signup,
    recruiter_login,
    recruiter_dashboard,
    job_details,
    applied_job,
    recruiter_profile,
    recruiter_logout
)

from candidate_app.views import (
    candidate_portal,
    candidate_signup,
    candidate_login,
    candidate_dashboard,
    candidate_profile,
    candidate_profile_update,
    view_detail,
    apply_job,
    scheduled,
    candidate_logout
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # ================= HOME =================
    path("", homepage, name="homepage"),

    # ================= RECRUITER =================
    path("recruiter/", recruiter_portal, name="recruiter_portal"),
    path("r_signup/", recruiter_signup, name="recruiter_signup"),
    path("r_login/", recruiter_login, name="recruiter_login"),
    path("r_dashboard/", recruiter_dashboard, name="recruiter_dashboard"),

    # ✅ ADD THESE (VERY IMPORTANT)
    path("job_details/", job_details, name="job_details"),
    path("applied_job/", applied_job, name="applied_job"),
    path("r_profile/", recruiter_profile, name="recruiter_profile"),
    path("r_logout/", recruiter_logout, name="recruiter_logout"),

    # ================= CANDIDATE =================
    path("candidate/", candidate_portal, name="candidate_portal"),
    path("c_signup/", candidate_signup, name="candidate_signup"),
    path("c_login/", candidate_login, name="candidate_login"),
    path("c_dashboard/", candidate_dashboard, name="candidate_dashboard"),

    path("c_profile/", candidate_profile, name="candidate_profile"),
    path("c_profile_update/", candidate_profile_update, name="candidate_profile_update"),
    path("view_detail/<int:id>", view_detail, name="view_detail"),
    path("apply_job/<int:id>", apply_job, name="apply_job"),
    path("result/", scheduled, name="result"),
    path("c_logout/", candidate_logout, name="candidate_logout"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)