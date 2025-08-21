from rest_framework import generics, filters
from django.db.models import Prefetch
from .models import Event, Venue
from .serializers import EventSerializer


class EventListView(generics.ListAPIView):
    serializer_class = EventSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name"]
    ordering_fields = ["date"]
    ordering = ["date"]

    def get_queryset(self):
        return (
            Event.objects.filter(status=Event.Status.OPEN)
            .select_related("venue")
        )
