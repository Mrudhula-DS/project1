from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from .models import Student

# --- Home Page ---
def home(request):
    return render(request, "home.html")


# --- Login ---
def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        pwd = request.POST.get("pwd")

        user = authenticate(request, username=username, password=pwd)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")


# --- Logout ---
def logout_page(request):
    logout(request)
    return redirect("login")


# --- Create Student ---
def create_stud(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        dept = request.POST.get("dept")

        Student.objects.create(name=name, age=age, dept=dept)
        return redirect("stud_list")

    return render(request, "create_stud.html")


# --- Read / List Students ---
def stud_list(request):
    students = Student.objects.all()
    return render(request, "stud_list.html", {"students": students})


# --- Update Student ---
def update_stud(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.age = request.POST.get("age")
        student.dept = request.POST.get("dept")
        student.save()
        return redirect("stud_list")

    return render(request, "update_stud.html", {"student": student})


# --- Delete Student ---
def delete_stud(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect("stud_list")

    # Optional confirmation page
    return render(request, "delete_stud.html", {"student": student})
