from django.contrib import admin
from .models import Course, QuestionPaper, Question, Submission

admin.site.register(Course)
admin.site.register(QuestionPaper)
admin.site.register(Question)
admin.site.register(Submission)
