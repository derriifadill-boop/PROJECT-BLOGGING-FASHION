# apps/core/api.py
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from django.utils.text import slugify
from .models import Artikel
from .serializers import ArtikelSerializer

class ArtikelViewSet(viewsets.ModelViewSet):
    queryset = Artikel.objects.all().order_by('-created_at')
    serializer_class = ArtikelSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        # Otomatis set penulis = user yang login
        serializer.save(penulis=self.request.user, slug=slugify(self.request.data.get('judul')))
    
    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        return Response({
            'message': 'Artikel berhasil ditambahkan',
            'record': response.data,
            'row': []
        }, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        
        # Update slug jika judul berubah
        if 'judul' in request.data:
            serializer.save(slug=slugify(request.data['judul']))
        else:
            serializer.save()
        
        return Response({
            'message': 'Artikel berhasil diupdate',
            'record': serializer.data,
            'row': []
        })
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return Response({
            'message': 'Artikel berhasil dihapus',
            'record': {},
            'row': []
        }, status=status.HTTP_200_OK)
    
    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        return Response({
            'message': 'Data artikel ditemukan',
            'record': [],
            'row': response.data
        })
    
    def retrieve(self, request, *args, **kwargs):
        response = super().retrieve(request, *args, **kwargs)
        return Response({
            'message': 'Detail artikel ditemukan',
            'record': response.data,
            'row': []
        })