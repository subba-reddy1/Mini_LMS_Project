from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Course, QuestionPaper, Question
from .serializers import CourseSerializer
from .permissions import IsTeacher


# ======================================================
# ===================== API VIEWS ======================
# ======================================================

# LIST COURSES
class CourseListView(generics.ListAPIView):
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        # Teacher sees only their courses
        if user.is_teacher():
            return Course.objects.filter(teacher=user)

        # Student sees all courses
        return Course.objects.all()


# CREATE COURSE (Teacher Only)
class CourseCreateView(generics.CreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsTeacher]

    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)


# UPDATE COURSE
class CourseUpdateView(generics.UpdateAPIView):
    serializer_class = CourseSerializer
    permission_classes = [IsTeacher]

    def get_queryset(self):
        return Course.objects.filter(teacher=self.request.user)


# DELETE COURSE
class CourseDeleteView(generics.DestroyAPIView):
    serializer_class = CourseSerializer
    permission_classes = [IsTeacher]

    def get_queryset(self):
        return Course.objects.filter(teacher=self.request.user)


# ======================================================
# ================= SUBMIT ANSWER API ==================
# ======================================================

class SubmitAnswerView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        answers = request.data.get("answers", [])

        if not answers:
            return Response(
                {"error": "No answers submitted"},
                status=status.HTTP_400_BAD_REQUEST
            )

        total_questions = len(answers)
        correct_count = 0

        for item in answers:
            question_id = item.get("question_id")
            selected_option = item.get("selected_option")

            try:
                question = Question.objects.get(id=question_id)

                if question.correct_option == int(selected_option):
                    correct_count += 1

            except Question.DoesNotExist:
                return Response(
                    {"error": f"Question {question_id} not found"},
                    status=status.HTTP_404_NOT_FOUND
                )

        return Response({
            "total_questions": total_questions,
            "correct_answers": correct_count,
            "score": f"{correct_count}/{total_questions}"
        })


# ======================================================
# ================= HTML PAGE VIEWS ====================
# ======================================================

# CREATE COURSE PAGE
@login_required
def create_course_page(request):
    if not request.user.is_teacher():
        return redirect("dashboard")

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        Course.objects.create(
            title=title,
            description=description,
            teacher=request.user
        )

        return redirect("dashboard")

    return render(request, "create_course.html")


# EDIT COURSE PAGE
@login_required
def edit_course_page(request, pk):
    course = get_object_or_404(Course, pk=pk, teacher=request.user)

    if request.method == "POST":
        course.title = request.POST.get("title")
        course.description = request.POST.get("description")
        course.save()
        return redirect("dashboard")

    return render(request, "edit_course.html", {"course": course})


# DELETE COURSE PAGE
@login_required
def delete_course_page(request, pk):
    course = get_object_or_404(Course, pk=pk, teacher=request.user)
    course.delete()
    return redirect("dashboard")


# ======================================================
# ===================== QUIZ PAGE ======================
# ======================================================

@login_required
def quiz_page(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    question_paper = QuestionPaper.objects.filter(course=course).first()
    questions = Question.objects.filter(question_paper=question_paper)

    # -------- SUBMIT QUIZ --------
    if request.method == "POST":
        score = 0
        total = questions.count()

        for question in questions:
            selected = request.POST.get(str(question.id))

            if selected and int(selected) == question.correct_option:
                score += 1

        return render(request, "quiz.html", {
            "course": course,
            "questions": questions,
            "score": score,
            "total": total,
            "show_result": True
        })

    # -------- SHOW QUIZ --------
    return render(request, "quiz.html", {
        "course": course,
        "questions": questions,
        "show_result": False
    })
from .models import QuestionPaper, Question
from django.contrib.auth.decorators import login_required

@login_required
def create_test_page(request, course_id):
    course = get_object_or_404(Course, id=course_id, teacher=request.user)

    if request.method == "POST":
        title = request.POST.get("title")

        test = QuestionPaper.objects.create(
            course=course,
            title=title
        )

        return redirect("add-question", test_id=test.id)

    return render(request, "create_test.html", {"course": course})


@login_required
def add_question_page(request, test_id):
    test = get_object_or_404(QuestionPaper, id=test_id)

    if request.method == "POST":
        Question.objects.create(
            question_paper=test,
            text=request.POST.get("question"),
            option1=request.POST.get("option1"),
            option2=request.POST.get("option2"),
            option3=request.POST.get("option3"),
            option4=request.POST.get("option4"),
            correct_option=request.POST.get("correct_option")
        )

        return redirect("add-question", test_id=test.id)

    return render(request, "add_question.html", {"test": test})
