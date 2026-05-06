from django.apps import AppConfig


class AttendanceqrscannerNotificationsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'attendance_qr_scanner_notifications'
    verbose_name = "ATTENDANCE QR SCANNER NOTIFICATION CONFIGS"

    def ready(self):
        import attendance_qr_scanner_notifications.signals
