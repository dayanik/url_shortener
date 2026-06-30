from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.core.cache import cache


from .models import ShortURL
from .serializers import ShortURLSerializer

import logging
import time


logger = logging.getLogger(__name__)


class ShortURLViewSet(viewsets.ModelViewSet):
    queryset = ShortURL.objects.all().order_by('-created_at')[:10]
    serializer_class = ShortURLSerializer

    def create(self, request, *args, **kwargs):
        start = time.perf_counter()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        obj = serializer.save()
        end = time.perf_counter() - start
        logger.info("%s completed in %.3f s", "post", end)
        return Response(self.get_serializer(obj, context={'request': request}).data)


def redirect_to_original(request, code):
    start = time.perf_counter()
    cache_key = f"shorturl:{code}"
    original_url = cache.get(cache_key)
    cash = 'get redis'

    if not original_url:
        cash = 'get db'
        obj = get_object_or_404(ShortURL, code=code)
        original_url = obj.original_url
        cache.set(cache_key, original_url, timeout=60 * 60)
    end = time.perf_counter() - start
    logger.info("%s completed in %.3f s", cash, end)
    return redirect(original_url)
