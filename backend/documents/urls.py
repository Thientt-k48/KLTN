from django.urls import path
from .views import DocumentDeleteView, DocumentListView, DocumentUploadView, DocumentCancelView, DocumentProcessView

urlpatterns = [
    path('', DocumentListView.as_view(), name='doc-list'),          # /api/docs
    path('upload/', DocumentUploadView.as_view(), name='document-upload'), # /api/docs/upload
    path('process/<str:doc_id>/', DocumentProcessView.as_view(), name='doc-process'),
    path('cancel/<str:pk>/', DocumentCancelView.as_view(), name='doc-cancel'),
    path('delete/<str:doc_id>/', DocumentDeleteView.as_view(), name='delete_document'),
]