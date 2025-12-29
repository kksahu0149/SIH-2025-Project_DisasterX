from django.contrib.auth import authenticate, get_user_model
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()  # custom user model

@api_view(["POST"])
def login_user(request):
    username = request.data.get("username")
    password = request.data.get("password")
    role = request.data.get("role")  # role sent from frontend

    if not username or not password or not role:
        return Response(
            {"detail": "Username, password, and role required"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    # Authenticate user
    user = authenticate(request, username=username, password=password)
    if not user:
        return Response(
            {"detail": "Invalid credentials"},
            status=status.HTTP_401_UNAUTHORIZED
        )

    # ✅ Correct role handling
    user_role = getattr(user, "role", None)  # assume role is a CharField on User
    if not user_role or user_role.strip().lower() != role.strip().lower():
        return Response(
            {"detail": f"User is not {role}"},
            status=status.HTTP_403_FORBIDDEN,
        )

    # Generate JWT token
    refresh = RefreshToken.for_user(user)
    return Response({
        "username": user.username,
        "role": user_role,  # send exact role name to frontend
        "token": str(refresh.access_token),
        "refresh": str(refresh)
    })
