from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import users
from .serializer import userSerializer

# Create your views here.
@api_view(['GET'])
def get_users(request):
    all_users=users.objects.all()
    print(f"DEBUG: Found {all_users.count()} users in DB")
    serializer=userSerializer(all_users,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_user(request):
    serializer=userSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])
def user_detail(request,pk):
    try:
        user=users.objects.get(pk=pk)
    except users.does_not_exist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer=userSerializer(user)
        return Response(serializer.data)
    
    elif request.method =='PUT':
        serializer=userSerializer(user,data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method =='DELETE':
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
