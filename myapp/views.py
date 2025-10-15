from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status, viewsets
from .models import person
from .serializers import PersonSerializer, LoginSerializer,RegisterSerializer
from rest_framework import viewsets
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from django.core.paginator import Paginator

from rest_framework.decorators import action


@api_view(['POST'])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
# Create your views here. 

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def index(request):
    if request.method == 'GET':
        persons = person.objects.all()
        serializer = PersonSerializer(persons, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = PersonSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
@api_view(['GET'])
def login (request):
    data = request.data
    serializer = LoginSerializer(data=data)
    if serializer.is_valid():
        data = serializer.validated_data
        print(data)
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class peopleviewset(viewsets.ModelViewSet):

    serializer_class = PersonSerializer
    queryset = person.objects.all()
    permission_classes = [IsAuthenticated]

    def list (self,request):
        search = request.GET.get('search')
        queryset = self.get_queryset()
        if search:
            queryset = queryset.filter(name__icontains=search)

        page_number = request.GET.get('page', 1)
        page_size = request.GET.get('page_size', 5)
        paginator = Paginator(queryset, page_size)
        page_obj = paginator.get_page(page_number)
        serializer = PersonSerializer(page_obj, many=True)
        return Response({'status':200,'message':'ok','data':serializer.data})

    @action(detail=True, methods=['post'])
    def send_mail(self, request, pk=None):
        obj = self.get_object()
        serializer = PersonSerializer(obj)
        # Logic to send email
        return Response({'status': 'mail sent', 'data': serializer.data}, status=status.HTTP_200_OK)

@api_view(['POST'])
def loginAPI(request):
    data = request.data
    serializer = LoginSerializer(data=data)
    if not serializer.is_valid():
        return Response({
            'status': False,
            'message': 'Invalid data',
            'data': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    print(serializer.data)
    user = authenticate(username=serializer.data['username'],
                        password=serializer.data['password'])
    if not user:
        return Response({
            'status': False,
            'message': 'Invalid credentials',
            'data': {}
        }, status=status.HTTP_401_UNAUTHORIZED)

    token, _ = Token.objects.get_or_create(user=user)
    print(token)
    return Response({
        'status': True,
        'message': 'Login successful',
        'data': {
            'token': str(token)
        }
    }, status=status.HTTP_200_OK)
@api_view(['POST'])
def logoutAPI(request):
    request.user.auth_token.delete()
    return Response({
        'status': True,
        'message': 'Logout successful'
    }, status=status.HTTP_200_OK)
