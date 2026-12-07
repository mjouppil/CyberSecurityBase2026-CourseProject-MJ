from django.apps import AppConfig


class PankkiConfig(AppConfig):
    name = 'pankki'

    def ready(self):
        from . import signals
