from django.apps import AppConfig
from django.db import connection


class ShortenConfig(AppConfig):
    name = "shorten"

'''    def ready(self):
        with connection.cursor() as cursor:
            cursor.execute("PRAGMA journal_mode=WAL;")
            cursor.execute("PRAGMA synchronous=NORMAL;")
            cursor.execute("PRAGMA busy_timeout=30000;")
'''
