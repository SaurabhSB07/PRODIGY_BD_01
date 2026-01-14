import uuid
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import UserSerializer

# In-memory storage
USERS_DB = {}


class UserListCreateView(APIView):

    def get(self, request):
        return Response(list(USERS_DB.values()), status=status.HTTP_200_OK)

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user_id = uuid.uuid4()
            user_data = {
                "id": user_id,
                "name": serializer.validated_data["name"],
                "email": serializer.validated_data["email"],
                "age": serializer.validated_data["age"],
            }
            USERS_DB[str(user_id)] = user_data
            return Response(user_data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserDetailView(APIView):

    def get(self, request, user_id):
        user = USERS_DB.get(user_id)
        if not user:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        return Response(user, status=status.HTTP_200_OK)

    def put(self, request, user_id):
        user = USERS_DB.get(user_id)
        if not user:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user.update(serializer.validated_data)
            return Response(user, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, user_id):
        if user_id not in USERS_DB:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        del USERS_DB[user_id]
        return Response(
            {"message": "User deleted successfully"},
            status=status.HTTP_200_OK
        )

