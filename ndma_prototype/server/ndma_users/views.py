from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .serializers import RegisterSerializer, UserSerializer, LoginSerializer
from .models import User
from rest_framework import status

@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    """
    Register new user. Returns created user (no token) — admin can create via admin or you can extend to auto-token.
    """
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """
    Accepts {username, password}.
    Returns {token, user, role}
    """
    serializer = LoginSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    username = serializer.validated_data['username']
    password = serializer.validated_data['password']
    user = authenticate(username=username, password=password)
    if not user:
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_400_BAD_REQUEST)
    token, _ = Token.objects.get_or_create(user=user)
    data = {
        'token': token.key,
        'role': user.role,
        'user': UserSerializer(user).data
    }
    return Response(data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile_view(request):
    """
    Return current user profile for frontend.
    """
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import AllowAny, IsAuthenticated
# from rest_framework.response import Response
# from django.contrib.auth import authenticate, get_user_model
# from rest_framework_simplejwt.tokens import RefreshToken
# from .serializers import RegisterSerializer, UserSerializer, LoginSerializer
# from rest_framework import status

# User = get_user_model()

# @api_view(['POST'])
# @permission_classes([AllowAny])
# def register_view(request):
#     """
#     Register new user. Returns created user (no token)
#     """
#     serializer = RegisterSerializer(data=request.data)
#     if serializer.is_valid():
#         user = serializer.save()
#         return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# @api_view(['POST'])
# @permission_classes([AllowAny])
# def login_view(request):
#     """
#     Accepts {username, password, role}.
#     Returns JWT {access, refresh, user info, role}.
#     """
#     username = request.data.get("username")
#     password = request.data.get("password")
#     role = request.data.get("role")

#     if not username or not password or not role:
#         return Response({"detail": "Username, password and role are required"},
#                         status=status.HTTP_400_BAD_REQUEST)

#     user = authenticate(username=username, password=password)
#     if not user:
#         return Response({"detail": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

#     if user.role != role:
#         return Response({"detail": f"User is not {role}"},
#                         status=status.HTTP_403_FORBIDDEN)

#     # Generate JWT token
#     refresh = RefreshToken.for_user(user)
#     data = {
#         "username": user.username,
#         "role": user.role,
#         "token": str(refresh.access_token),
#         "refresh": str(refresh)
#     }
#     return Response(data)

# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def profile_view(request):
#     """
#     Return current user profile for frontend.
#     """
#     serializer = UserSerializer(request.user)
#     return Response(serializer.data)

