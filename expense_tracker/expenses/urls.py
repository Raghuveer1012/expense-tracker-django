from django.urls import path,include
# from .views import ExpenseView
# from .views import ExpenseListCreateView, ExpenseDetailView

from rest_framework.routers import DefaultRouter
from .views import ExpenseViewSet


rounter = DefaultRouter()
rounter.register('expenses',ExpenseViewSet,basename='expenses')
urlpatterns = [
    # path("expenses/",ExpenseView.as_view()),

    # path('expenses/', ExpenseListCreateView.as_view()),
    # path('expenses/<int:pk>/', ExpenseDetailView.as_view()),

    path('',include(rounter.urls)),

]
