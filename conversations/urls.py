from django.urls import path
from .views import UploadConversation, AnalyseConversation, AnalysisList

urlpatterns = [
    path('upload/', UploadConversation.as_view(), name='upload_conversation'),
    path('analyse/', AnalyseConversation.as_view(), name='analyse_conversation'),
    path('reports/', AnalysisList.as_view(), name='analysis_reports'),
]
