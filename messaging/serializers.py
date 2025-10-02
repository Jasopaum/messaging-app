from rest_framework import serializers

from .models import Conversation, Message


class ConversationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conversation
        fields = (
            "id",
            "title",
            "participants",
        )
        read_only_fields = (
            "id",
            "participants",
        )


class RetrieveSimilarConversationSerializer(serializers.Serializer):
    participant_ids = serializers.ListField(child=serializers.IntegerField())


class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = (
            "id",
            "body",
            "author",
            "conversation",
        )
        read_only_fields = (
            "id",
        )
