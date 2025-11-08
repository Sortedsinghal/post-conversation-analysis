from rest_framework import serializers
from .models import Conversation, Message, ConversationAnalysis

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'sender', 'text', 'timestamp']


class ConversationSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)

    class Meta:
        model = Conversation
        fields = ['id', 'title', 'created_at', 'messages']


class ConversationUploadSerializer(serializers.Serializer):
    title = serializers.CharField(required=False, allow_blank=True)
    messages = serializers.ListField()

    def validate_messages(self, value):
        # Check if messages list is valid
        if not isinstance(value, list):
            raise serializers.ValidationError('messages must be a list')
        for item in value:
            if not isinstance(item, dict):
                raise serializers.ValidationError('each message must be an object')
            if 'sender' not in item or ('message' not in item and 'text' not in item):
                raise serializers.ValidationError('each message must have sender and message/text')
        return value


class ConversationAnalysisSerializer(serializers.ModelSerializer):
    conversation = ConversationSerializer(read_only=True)

    class Meta:
        model = ConversationAnalysis
        fields = '__all__'
