from django.shortcuts import get_object_or_404, redirect
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import ShortURL
from .serializers import ShortURLSerializer


class ShortURLViewSet(viewsets.ModelViewSet):
    queryset = ShortURL.objects.all().order_by('-created_at')[:10]
    serializer_class = ShortURLSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        obj = serializer.save()
        return Response(self.get_serializer(obj, context={'request': request}).data)


def redirect_to_original(request, code):
    obj = get_object_or_404(ShortURL, code=code)
    obj.clicks += 1
    obj.save(update_fields=['clicks'])
    return redirect(obj.original_url)
