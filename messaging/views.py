from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from . import models, serializers


class MessageViewSet(viewsets.ModelViewSet):
    queryset = models.Message.objects.all()
    serializer_class = serializers.MessageSerializer


class ConversationViewSet(viewsets.ModelViewSet):
    queryset = models.Conversation.objects.all()
    serializer_class = serializers.ConversationSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        
        instance.is_read = True
        instance.save()
        
        serializer = self.get_serializer(instance)
        
        return Response(serializer.data)
    
    @action(
        methods=["POST"],
        detail=False,
        serializer_class=serializers.RetrieveSimilarConversationSerializer,
        url_name="retrieve-similar",
    )
    def retrieve_similar(self, request):
        """
        Returns a conversation that already exists with the same users
        """
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
        
        participant_ids = serializer.validated_data["participant_ids"]
        conversations = self.get_queryset()
        for conversation in conversations:
            conv_participants = conversation.participants.all()
            if [p.id for p in conv_participants] == participant_ids:
                serializer = serializers.ConversationSerializer(conversations, many=True)
                return Response(serializer.data)

            return Response(status=status.HTTP_404_NOT_FOUND)
