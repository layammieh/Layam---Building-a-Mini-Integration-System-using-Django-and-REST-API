from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from student_app.views import StudentViewSet
from library_app.views import LibraryViewSet
from payment_app.views import PaymentViewSet

router = DefaultRouter()
router.register(r'student', StudentViewSet)
router.register(r'library', LibraryViewSet)
router.register(r'payment', PaymentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
    path('hub/', include('integration_hub.urls')),
]
