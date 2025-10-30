from rest_framework import generics
from .serializers import RegisterSerializer
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# Registro de clientes
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

# Login JWT e refresh já vêm prontos do simplejwt
# TokenObtainPairView → POST /api/token/ (login)
# TokenRefreshView → POST /api/token/refresh/ (refresh token)
