from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import ExpenseSerializer
import logging

logger = logging.getLogger(__name__)

class ExpenseCreateView(APIView):
    def post(self, request):
        serializer = ExpenseSerializer(data=request.data)
        if serializer.is_valid():
            expense = serializer.save()
            logger.info(f'Expense created: User ID: {request.user.id}, Expense ID: {expense.id}, Timestamp: {expense.created_at}')
            return Response({'message': 'Expense created successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)