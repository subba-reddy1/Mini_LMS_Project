from .views import quiz_page
from django.urls import path
from .views import (
    CourseListView,
    CourseCreateView,
    CourseUpdateView,
    CourseDeleteView,
    SubmitAnswerView,
    create_course_page,
    edit_course_page,
    delete_course_page,
)

urlpatterns = [
    # ======================
    # 🔹 API URLs (DRF)
    # ======================
    path('', CourseListView.as_view(), name='course-list'),
    path('create/', CourseCreateView.as_view(), name='course-create'),
    path('<int:pk>/update/', CourseUpdateView.as_view(), name='course-update'),
    path('<int:pk>/delete/', CourseDeleteView.as_view(), name='course-delete'),
    path('submit/', SubmitAnswerView.as_view(), name='submit-answer'),
    path('<int:course_id>/quiz/', quiz_page, name='quiz-page'),


    # ======================
    # 🔹 HTML Page URLs
    # ======================
    path('create-page/', create_course_page, name='course-create-page'),
    path('edit-page/<int:pk>/', edit_course_page, name='course-edit-page'),
    path('delete-page/<int:pk>/', delete_course_page, name='course-delete-page'),
]
from .views import create_test_page, add_question_page

urlpatterns += [
    path('<int:course_id>/create-test/', create_test_page, name='create-test'),
    path('<int:test_id>/add-question/', add_question_page, name='add-question'),
]
