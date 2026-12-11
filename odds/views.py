
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView, ListCreateAPIView
from rest_framework.permissions import IsAdminUser, AllowAny

from django.shortcuts import get_object_or_404

from .models import Match, Bookmaker, CurrentOdds, OddsHistory

from .serializers import (
    MatchSerializer,
    BookmakerSerializer,
    CurrentOddsSerializer,
    OddsHistorySerializer,
)


class MatchListView(APIView):

    permission_classes = [AllowAny, ]

    def get(self, request):
        matches = Match.objects.all()

        team = request.query_params.get("team")
        status = request.query_params.get("status")

        if team:
            matches = matches.filter(
                home_team__icontains=team 
            ) | matches.filter(
                away_team__icontains=team
            )

        if status:
            matches = matches.filter(
                status__iexact=status
            )

        serializer = MatchSerializer(
            matches,
            many=True
        )

        return Response(serializer.data)


class MatchDetailView(RetrieveAPIView):

    queryset = Match.objects.all()
    serializer_class = MatchSerializer
    lookup_field = "id"
    lookup_url_kwarg = "match_id"

    permission_classes = [AllowAny, ]


class MatchUpdateView(UpdateAPIView):

    queryset = Match.objects.all()

    serializer_class = MatchSerializer

    lookup_field = "id"
    lookup_url_kwarg = "match_id"

    permission_classes = [IsAdminUser, ]

class MatchDeleteView(DestroyAPIView):
    
    queryset = Match.objects.all()
    serializer_class = MatchSerializer
    lookup_field = "id"
    lookup_url_kwarg = "match_id"

    permission_classes = [IsAdminUser, ]


class MatchCreateView(CreateAPIView):

    queryset = Match.objects.all()
    serializer_class = MatchSerializer

    permission_classes = [IsAdminUser, ]


class BookmakerListView(ListAPIView):


    queryset = Bookmaker.objects.all()
    serializer_class = BookmakerSerializer

    permission_classes = [AllowAny, ]

class BookmakerListCreateView(ListCreateAPIView):

    queryset = Bookmaker.objects.all()
    serializer_class = BookmakerSerializer

    permission_classes = [IsAdminUser, ]

class CurrentOddsListView(ListAPIView):

    queryset = CurrentOdds.objects.all()
    serializer_class = CurrentOddsSerializer

    permission_classes = [AllowAny, ]


class MatchOddsView(APIView):

    permission_classes = [AllowAny, ]

    def get(self, request, match_id):
        match = get_object_or_404(Match, id=match_id)

        odds = CurrentOdds.objects.filter(
            match=match
        )

        serializer = CurrentOddsSerializer(
            odds,
            many=True
        )

        return Response(serializer.data)


class OddsHistoryListView(ListAPIView):

    queryset = OddsHistory.objects.all()
    serializer_class = OddsHistorySerializer
    permission_classes = [AllowAny, ]