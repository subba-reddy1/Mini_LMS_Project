from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout


# ================= LOGIN VIEW =================
class CustomLoginView(LoginView):
    template_name = "login.html"

    def get_success_url(self):
        return reverse_lazy("dashboard")


# ================= DASHBOARD VIEW =================
@login_required
def dashboard_view(request):
    user = request.user

    from courses.models import Course

    if user.is_teacher():
        courses = Course.objects.filter(teacher=user)
        return render(request, "dashboard.html", {
            "role": "teacher",
            "courses": courses
        })

    courses = Course.objects.all()
    return render(request, "dashboard.html", {
        "role": "student",
        "courses": courses
    })


# ================= LOGOUT VIEW =================
def logout_view(request):
    logout(request)
    return redirect("login")
