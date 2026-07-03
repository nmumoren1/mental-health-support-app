from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/accounts/', include('apps.accounts.urls')),
    path('api/mood/', include('apps.mood_tracking.urls')),
    path('api/therapy/', include('apps.therapy.urls')),
    path('api/crisis/', include('apps.crisis.urls')),
    path('api/community/', include('apps.community.urls')),
    path('api/journal/', include('apps.journal.urls')),
    path('api/notifications/', include('apps.notifications.urls')),
]