from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Excuse
from .serializers import ExcuseSerializer

from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
import random

class ExcuseViewSet(viewsets.ModelViewSet):
    """A viewset for viewing and editing excuse instances."""

    queryset = Excuse.objects.all().order_by('-created_at')
    serializer_class = ExcuseSerializer
    permission_classes = [AllowAny]

    @action(detail=False, methods=['get'], url_path='random')
    def random(self, request):
        """Return a random excuse."""
        excuses = list(self.queryset)
        if not excuses:
            return Response(status=status.HTTP_404_NOT_FOUND)
        excuse = random.choice(excuses)
        serializer = self.get_serializer(excuse)
        return Response(serializer.data)
