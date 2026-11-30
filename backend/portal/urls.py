from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from .views import (RegisterView, LandPlotViewSet, FarmViewSet, NewsViewSet,
                   RegistrationRequestViewSet, me, estimate_land, request_demo_number)
router = DefaultRouter()
router.register("lands", LandPlotViewSet, basename="land")
router.register("farms", FarmViewSet)
router.register("news", NewsViewSet)
router.register("registration-requests", RegistrationRequestViewSet, basename="registration-request")
urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", obtain_auth_token),
    path("me/", me),
    path("estimate-land/", estimate_land),
    path("lands/<int:pk>/request-number/", request_demo_number),
    path("", include(router.urls)),
]
