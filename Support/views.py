from django.shortcuts import render, get_object_or_404
import json
from django.http import JsonResponse
from orders.models import Order
from .models import Conversation, Message
from .agents import run_support_agent

def chat(request, order_id):
    if request.method == 'POST':
        data=json.loads(request.body)
        user_message=data.get("message")

        if not user_message:
            return JsonResponse({"message": "Empty message"}, status=400)
        # print("user message==>",user_message)
        order=get_object_or_404(Order, id=order_id, user=request.user)

        conversation, created=Conversation.objects.get_or_create(user=request.user, order=order )

        Message.objects.create(conversation=conversation, role="user", content=user_message)

        #send user message and conversation to LLM
        reply= run_support_agent(user_message, conversation.id, order.id, request.user.id)
        #store LLM REPLY
        Message.objects.create(conversation=conversation,role="assistant", content=reply)

        return JsonResponse({"reply": reply})
