"""
Comando de Django para regenerar todos los códigos QR con la IP actual
"""
from django.core.management.base import BaseCommand
from quiz.models import Estacion
import socket


class Command(BaseCommand):
    help = 'Regenera todos los códigos QR de las estaciones con la IP actual del servidor'

    def obtener_ip_local(self):
        """Detecta la IP local actual"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(0.1)
            s.connect(('8.8.8.8', 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return 'localhost'

    def handle(self, *args, **options):
        # Detectar IP actual
        ip_actual = self.obtener_ip_local()
        self.stdout.write(self.style.SUCCESS(f'IP detectada: {ip_actual}'))
        
        # Obtener todas las estaciones
        estaciones = Estacion.objects.all()
        total = estaciones.count()
        
        if total == 0:
            self.stdout.write(self.style.WARNING('No hay estaciones para regenerar'))
            return
        
        self.stdout.write(f'Regenerando códigos QR para {total} estaciones...')
        
        # Regenerar QR de cada estación
        count_exito = 0
        count_error = 0
        
        for estacion in estaciones:
            try:
                estacion.generarQR()
                self.stdout.write(self.style.SUCCESS(f'✓ {estacion.nombre}'))
                count_exito += 1
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'✗ {estacion.nombre}: {str(e)}'))
                count_error += 1
        
        # Resumen
        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS(f'Regeneración completada:'))
        self.stdout.write(f'  • Exitosos: {count_exito}')
        if count_error > 0:
            self.stdout.write(self.style.ERROR(f'  • Errores: {count_error}'))
        self.stdout.write(f'  • IP utilizada: {ip_actual}')
