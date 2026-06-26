from rest_framework import serializers
from .models import ShortURL


class ShortURLSerializer(serializers.ModelSerializer):
    short_url = serializers.SerializerMethodField()

    class Meta:
        model = ShortURL
        fields = ['id', 'original_url', 'code', 'short_url', 'clicks']
        read_only_fields = ['code', 'clicks']

    def get_short_url(self, obj):
        request = self.context.get('request')
        return request.build_absolute_uri(f"/{obj.code}/")
