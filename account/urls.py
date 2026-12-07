from rest_framework.routers import DefaultRouter
from django.urls import path,include
from .views import UserAccountViewset,UserregistrationAPIView,UserLoginApiView,UserLogoutView
router = DefaultRouter()

router.register('list',UserAccountViewset)
urlpatterns = [
    path('',include(router.urls)),
    path('register/',UserregistrationAPIView.as_view(),name='register'),
    path('login/',UserLoginApiView.as_view(),name='login'),
    path('logout/',UserLogoutView.as_view(),name='logout'),
]
