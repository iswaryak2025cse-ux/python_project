from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from core import views as core_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', core_views.home, name='home'),
    path('login/', core_views.login_view, name='login'),
    path('logout/', core_views.logout_view, name='logout'),
    path('dashboard/', core_views.dashboard, name='dashboard'),

    # Student pages
    path('attendance/', core_views.attendance_view, name='attendance'),
    path('assignments/', core_views.assignments_view, name='assignments'),
    path('assignments/<int:pk>/submit/', core_views.submit_assignment, name='submit_assignment'),
    path('grades/', core_views.grades_view, name='grades'),
    path('messages/', core_views.messages_view, name='messages_page'),
    path('messages/send/', core_views.send_message, name='send_message'),

    # Faculty pages
    path('faculty/attendance/', core_views.faculty_attendance, name='faculty_attendance'),
    path('faculty/attendance/mark/', core_views.mark_attendance, name='mark_attendance'),
    path('faculty/assignments/create/', core_views.create_assignment, name='create_assignment'),
    path('faculty/submissions/', core_views.view_submissions, name='view_submissions'),
    path('faculty/submissions/<int:pk>/grade/', core_views.grade_submission, name='grade_submission'),
    path('faculty/announcements/create/', core_views.create_announcement, name='create_announcement'),

    # Admin pages
    path('admin-panel/', core_views.admin_panel, name='admin_panel'),
    path('admin-panel/add-user/', core_views.add_user, name='add_user'),
    path('admin-panel/delete-user/<int:pk>/', core_views.delete_user, name='delete_user'),
]
