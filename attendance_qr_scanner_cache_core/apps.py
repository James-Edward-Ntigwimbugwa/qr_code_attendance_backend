from django.apps import AppConfig


class AttendanceqrscannerCacheCoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'attendance_qr_scanner_cache_core'
    def ready(self):
        import attendance_qr_scanner_cache_core.signals