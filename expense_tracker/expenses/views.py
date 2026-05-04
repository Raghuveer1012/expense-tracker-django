## function base view

# from django.shortcuts import render
# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.response import Response
# from .serializers import ExpenseSerializer
# from .models import Expense
# from rest_framework.permissions import IsAuthenticated


# @api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])
# def get_expenses(request):
#     if request.method == 'GET':
#         expenses = Expense.objects.all()
#         serializer = ExpenseSerializer(expenses, many=True)
#         return Response(serializer.data)

#     elif request.method == 'POST':
#         serializer = ExpenseSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors)


## class base view 

# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from .models import Expense
# from .serializers import ExpenseSerializer

# class ExpenseView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         expenses = Expense.objects.filter(user=request.user)
#         serializer = ExpenseSerializer(expenses, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = ExpenseSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(user=request.user)
#             return Response(serializer.data)
#         return Response(serializer.errors)


# # generic view

# from rest_framework import generics
# from rest_framework.permissions import IsAuthenticated
# from .models import Expense
# from .serializers import ExpenseSerializer

# class ExpenseListCreateView(generics.ListCreateAPIView):
#     serializer_class = ExpenseSerializer
#     permission_classes = [IsAuthenticated]

#     def get_queryset(self):
#         return Expense.objects.filter(user=self.request.user)

#     def perform_create(self, serializer):
#         serializer.save(user=self.request.user)

# class ExpenseDetailView(generics.RetrieveUpdateDestroyAPIView):
#     serializer_class = ExpenseSerializer
#     permission_classes = [IsAuthenticated]

#     def get_queryset(self):
#         return Expense.objects.filter(user=self.request.user)

## routing - auto url , viewsets

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Expense
from .serializers import ExpenseSerializer

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

class ExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter]

    filterset_fields = ['category', 'date']
    search_fields = ['description']


    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)