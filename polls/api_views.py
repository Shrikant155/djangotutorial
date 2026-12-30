from rest_framework import viewsets
from .models import Choice, Question
from .serializers import ChoiceSerializer, QuestionSerializer
from rest_framework.permissions import IsAuthenticated

class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.order_by("-pub_date")
    serializer_class = QuestionSerializer
    permission_classes = [IsAuthenticated]

class ChoiceViewSet(viewsets.ModelViewSet):
    queryset = Choice.objects.all()
    serializer_class = ChoiceSerializer
    permission_classes = [IsAuthenticated]

