from django.contrib import admin
from .models import AgentLog, Message, Conversation

admin.site.register(Conversation)
admin.site.register(AgentLog)
admin.site.register(Message)

