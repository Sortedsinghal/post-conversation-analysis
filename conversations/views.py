from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import ListAPIView

from .models import Conversation, Message, ConversationAnalysis
from .serializers import (
    ConversationUploadSerializer,
    ConversationSerializer,
    ConversationAnalysisSerializer
)
from .analysis import compute_scores


class UploadConversation(APIView):
    """
    POST /api/conversations/upload/
    Accepts JSON with 'title' and 'messages' (list of {sender, message} objects)
    Creates a Conversation and its Messages in the database.
    """
    def post(self, request):
        serializer = ConversationUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        # Create conversation
        conversation = Conversation.objects.create(title=data.get('title', ''))

        # Create messages
        for msg in data['messages']:
            Message.objects.create(
                conversation=conversation,
                sender=msg['sender'],
                text=msg.get('message') or msg.get('text', '')
            )

        return Response({'conversation_id': conversation.id}, status=status.HTTP_201_CREATED)


class AnalyseConversation(APIView):
    """
    POST /api/conversations/analyse/
    Accepts { "conversation_id": N }
    Runs analysis logic and saves results.
    """
    def post(self, request):
        conv_id = request.data.get('conversation_id')
        if not conv_id:
            return Response({'error': 'conversation_id required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            conversation = Conversation.objects.get(pk=conv_id)
        except Conversation.DoesNotExist:
            return Response({'error': 'Conversation not found'}, status=status.HTTP_404_NOT_FOUND)

        # Collect all messages
        messages = [{'sender': m.sender, 'message': m.text} for m in conversation.messages.all().order_by('timestamp')]

        # Run the analysis
        scores = compute_scores(messages)

        # Save or update analysis
        obj, _ = ConversationAnalysis.objects.update_or_create(
            conversation=conversation,
            defaults={
                'clarity_score': scores['clarity_score'],
                'relevance_score': scores['relevance_score'],
                'accuracy_score': scores['accuracy_score'],
                'completeness_score': scores['completeness_score'],
                'sentiment': scores['sentiment'],
                'empathy_score': scores['empathy_score'],
                'response_time_avg': scores['response_time_avg'],
                'resolution': scores['resolution'],
                'escalation': scores['escalation'],
                'fallback_count': scores['fallback_count'],
                'overall_score': scores['overall_score'],
            }
        )

        return Response(ConversationAnalysisSerializer(obj).data, status=status.HTTP_200_OK)


class AnalysisList(ListAPIView):
    """
    GET /api/conversations/reports/
    Lists all past conversation analyses.
    """
    queryset = ConversationAnalysis.objects.select_related('conversation').all().order_by('-created_at')
    serializer_class = ConversationAnalysisSerializer
