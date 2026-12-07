from django.shortcuts import redirect
from rest_framework import viewsets
from .models import UserAccount
from .serializers import (
    UserAccountSerializer,
    RegistrationSerializer,
    UserLoginSerializer
)
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate, logout, login
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication


class UserAccountViewset(viewsets.ModelViewSet):
    queryset = UserAccount.objects.all()
    serializer_class = UserAccountSerializer


class UserregistrationAPIView(APIView):
    serializer_class = RegistrationSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():
            user = serializer.save()

            # Activate the account immediately
            user.is_active = True
            user.save()

            return Response(
                {
                    "message": "Registration successful. You can now log in."
                },
                status=201
            )

        return Response(serializer.errors, status=400)


class UserLoginApiView(APIView):
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)

        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']

            user = authenticate(username=username, password=password)

            if user:
                token, _ = Token.objects.get_or_create(user=user)
                login(request, user)

                return Response({
                    'token': token.key,
                    'user_id': user.id
                })

            else:
                return Response({'error': "Invalid Credential"})

        return Response(serializer.errors)


class UserLogoutView(APIView):
    def get(self, request):
        request.user.auth_token.delete()
        logout(request)
        return redirect('login')