from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator
import qrcode
from io import BytesIO
from django.core.files import File
from PIL import Image
import os


class Usuario(models.Model):
    """
    Modelo para usuarios del quiz (visitantes del centro de visitantes)
    """
    nombreUsuario = models.CharField(max_length=100, unique=True, verbose_name="Nombre de Usuario")
    fechaRegistro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    puntajeTotal = models.IntegerField(default=0, verbose_name="Puntaje Total")

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
        ordering = ['-puntajeTotal', '-fechaRegistro']

    def __str__(self):
        return self.nombreUsuario

    def registrarse(self):
        """Método para registrar un usuario"""
        self.save()
        return True

    def obtenerPuntaje(self):
        """Retorna el puntaje total del usuario"""
        return self.puntajeTotal
    
    def actualizarPuntajeTotal(self):
        """Actualiza el puntaje total del usuario basado en el mejor intento por estación"""
        from django.db.models import Sum
        
        # Obtener todas las estaciones ÚNICAS en las que el usuario ha participado
        estaciones_ids = set(Respuesta.objects.filter(
            sesion__usuario=self
        ).values_list('pregunta__estacion', flat=True))
        
        # Para cada estación, obtener el mejor puntaje (máximo)
        puntaje_total = 0
        for estacion_id in estaciones_ids:
            # Obtener todas las sesiones de este usuario en esta estación
            sesiones_estacion = Sesion.objects.filter(
                usuario=self,
                respuestas__pregunta__estacion_id=estacion_id
            ).distinct()
            
            # Para cada sesión, calcular el puntaje total de esa estación
            mejor_puntaje = 0
            for sesion in sesiones_estacion:
                puntaje_sesion = Respuesta.objects.filter(
                    sesion=sesion,
                    pregunta__estacion_id=estacion_id
                ).aggregate(Sum('puntajeEstacion'))['puntajeEstacion__sum'] or 0
                
                if puntaje_sesion > mejor_puntaje:
                    mejor_puntaje = puntaje_sesion
            
            puntaje_total += mejor_puntaje
        
        self.puntajeTotal = puntaje_total
        self.save()
        return puntaje_total


class Administrador(models.Model):
    """
    Modelo para administradores del sistema
    Extiende el modelo User de Django para la autenticación
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='administrador')
    email = models.EmailField(unique=True, verbose_name="Email")

    class Meta:
        verbose_name = "Administrador"
        verbose_name_plural = "Administradores"

    def __str__(self):
        return self.user.username

    def registrarse(self):
        """Método para registrar un administrador"""
        self.save()
        return True

    def obtenerPuntaje(self):
        """Los administradores no tienen puntaje"""
        return 0


class Estacion(models.Model):
    """
    Modelo para estaciones del centro de visitantes
    """
    nombre = models.CharField(max_length=200, unique=True, verbose_name="Nombre de la Estación")
    descripcion = models.TextField(verbose_name="Descripción")
    codigoQR = models.ImageField(upload_to='qr_codes/', blank=True, null=True, verbose_name="Código QR")
    fechaRegistro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    fechaModificacion = models.DateTimeField(auto_now=True, verbose_name="Fecha de Modificación")
    activa = models.BooleanField(default=True, verbose_name="Activa")

    class Meta:
        verbose_name = "Estación"
        verbose_name_plural = "Estaciones"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

    def generarQR(self, request=None):
        """
        Genera un código QR único para la estación
        Detecta automáticamente la IP del servidor
        """
        from django.conf import settings
        import socket
        
        if not self.pk:
            self.save()
        
        # Detectar la IP actual del servidor usando socket (más confiable)
        def obtener_ip_local():
            try:
                # Crear un socket para obtener la IP local
                s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                s.settimeout(0.1)
                # No necesita conectarse realmente, solo resuelve la IP
                s.connect(('8.8.8.8', 80))
                ip = s.getsockname()[0]
                s.close()
                return ip
            except Exception:
                return 'localhost'
        
        # Siempre usar detección automática por socket (más confiable que request.get_host)
        server_ip = obtener_ip_local()
        
        server_port = getattr(settings, 'SERVER_PORT', '8000')
        url = f'http://{server_ip}:{server_port}/quiz/estacion/{self.pk}/'
        
        # Generar QR
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Guardar en BytesIO
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        # Guardar en el campo ImageField
        filename = f'qr_estacion_{self.pk}_{self.nombre.replace(" ", "_")}.png'
        self.codigoQR.save(filename, File(buffer), save=False)
        self.save()
        
        return True

    def activar(self):
        """Activa la estación"""
        self.activa = True
        self.save()

    def desactivar(self):
        """Desactiva la estación"""
        self.activa = False
        self.save()

    def obtenerPreguntas(self):
        """Retorna todas las preguntas de esta estación"""
        return self.preguntas.filter(activa=True)


class Pregunta(models.Model):
    """
    Modelo para preguntas del quiz
    """
    estacion = models.ForeignKey(Estacion, on_delete=models.CASCADE, related_name='preguntas', verbose_name="Estación")
    texto = models.TextField(verbose_name="Texto de la Pregunta")
    puntos = models.IntegerField(default=10, validators=[MinValueValidator(1)], verbose_name="Puntos")
    tiempoLimite = models.IntegerField(default=30, validators=[MinValueValidator(5), MaxValueValidator(300)], verbose_name="Tiempo Límite (segundos)", help_text="Tiempo en segundos para responder (5-300)")
    imageURL = models.ImageField(upload_to='preguntas/', blank=True, null=True, verbose_name="Imagen de Apoyo")
    fechaCreacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    fechaModificacion = models.DateTimeField(auto_now=True, verbose_name="Fecha de Modificación")
    activa = models.BooleanField(default=True, verbose_name="Activa")

    class Meta:
        verbose_name = "Pregunta"
        verbose_name_plural = "Preguntas"
        ordering = ['estacion', 'fechaCreacion']

    def __str__(self):
        return f"{self.estacion.nombre} - {self.texto[:50]}"

    def validar(self):
        """Valida que la pregunta tenga al menos 2 opciones y una correcta"""
        opciones = self.opciones.all()
        if opciones.count() < 2:
            return False
        if not opciones.filter(esCorrecta=True).exists():
            return False
        return True

    def editar(self, **kwargs):
        """Edita los campos de la pregunta"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self.save()
        return True


class Opcion(models.Model):
    """
    Modelo para opciones de respuesta de las preguntas
    """
    pregunta = models.ForeignKey(Pregunta, on_delete=models.CASCADE, related_name='opciones', verbose_name="Pregunta")
    texto = models.CharField(max_length=500, verbose_name="Texto de la Opción")
    esCorrecta = models.BooleanField(default=False, verbose_name="Es Correcta")

    class Meta:
        verbose_name = "Opción"
        verbose_name_plural = "Opciones"
        ordering = ['id']

    def __str__(self):
        return f"{self.texto} ({'Correcta' if self.esCorrecta else 'Incorrecta'})"

    def verificar(self):
        """Verifica si la opción es correcta"""
        return self.esCorrecta


class Sesion(models.Model):
    """
    Modelo para sesiones de quiz de los usuarios
    """
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='sesiones', verbose_name="Usuario")
    fecha = models.DateTimeField(auto_now_add=True, verbose_name="Fecha")
    posicion = models.IntegerField(default=0, verbose_name="Posición Actual")

    class Meta:
        verbose_name = "Sesión"
        verbose_name_plural = "Sesiones"
        ordering = ['-fecha']

    def __str__(self):
        return f"Sesión de {self.usuario.nombreUsuario} - {self.fecha.strftime('%d/%m/%Y %H:%M')}"

    def iniciar(self):
        """Inicia una nueva sesión"""
        self.save()
        return True

    def finalizar(self):
        """Finaliza la sesión y actualiza estadísticas"""
        # Calcular estadísticas si es necesario
        return True

    def calcularEstadisticas(self):
        """Calcula las estadísticas de la sesión"""
        respuestas = self.respuestas.all()
        total = respuestas.count()
        aciertos = respuestas.filter(puntajeEstacion__gt=0).count()
        porcentaje = (aciertos / total * 100) if total > 0 else 0
        
        return {
            'total': total,
            'aciertos': aciertos,
            'porcentaje': porcentaje
        }


class Respuesta(models.Model):
    """
    Modelo para respuestas de los usuarios
    """
    sesion = models.ForeignKey(Sesion, on_delete=models.CASCADE, related_name='respuestas', verbose_name="Sesión")
    pregunta = models.ForeignKey(Pregunta, on_delete=models.CASCADE, verbose_name="Pregunta")
    opcion = models.ForeignKey(Opcion, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Opción Seleccionada")
    fechaRespuesta = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Respuesta")
    puntajeEstacion = models.IntegerField(default=0, verbose_name="Puntaje de la Estación")
    aciertos = models.IntegerField(default=0, verbose_name="Aciertos")
    porcentajeExito = models.FloatField(default=0.0, verbose_name="Porcentaje de Éxito")

    class Meta:
        verbose_name = "Respuesta"
        verbose_name_plural = "Respuestas"
        ordering = ['-fechaRespuesta']

    def __str__(self):
        return f"Respuesta de {self.sesion.usuario.nombreUsuario} - {self.pregunta.texto[:30]}"

    def calcularPuntos(self):
        """Calcula los puntos obtenidos por la respuesta"""
        # Si no hay opción (tiempo agotado), es incorrecto
        if self.opcion is None:
            self.puntajeEstacion = 0
            self.aciertos = 0
        elif self.opcion.esCorrecta:
            self.puntajeEstacion = self.pregunta.puntos
            self.aciertos = 1
        else:
            self.puntajeEstacion = 0
            self.aciertos = 0
        self.save()
        
        # NO actualizar puntaje total aquí, se hará al finalizar el quiz
        return self.puntajeEstacion

    def verificar(self):
        """Verifica si la respuesta es correcta"""
        return self.opcion.esCorrecta


class Leaderboard(models.Model):
    """
    Modelo para el leaderboard (tabla de posiciones)
    """
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='leaderboard_entries', verbose_name="Usuario")
    fecha = models.DateTimeField(auto_now_add=True, verbose_name="Fecha")
    posicion = models.IntegerField(default=0, verbose_name="Posición")

    class Meta:
        verbose_name = "Entrada de Leaderboard"
        verbose_name_plural = "Leaderboard"
        ordering = ['posicion', '-usuario__puntajeTotal']

    def __str__(self):
        return f"{self.posicion}. {self.usuario.nombreUsuario} - {self.usuario.puntajeTotal} pts"

    def actualizar(self):
        """Actualiza las posiciones del leaderboard"""
        # Obtener solo usuarios con puntaje mayor a 0, ordenados por puntaje
        usuarios = Usuario.objects.filter(puntajeTotal__gt=0).order_by('-puntajeTotal', 'fechaRegistro')[:10]
        
        # Limpiar leaderboard actual
        Leaderboard.objects.all().delete()
        
        # Crear nuevas entradas solo si hay usuarios con puntaje
        for idx, usuario in enumerate(usuarios, start=1):
            Leaderboard.objects.create(
                usuario=usuario,
                posicion=idx
            )
        
        return True

    @staticmethod
    def obtenerTop10():
        """Retorna el top 10 del leaderboard"""
        return Leaderboard.objects.select_related('usuario').all()[:10]

    @staticmethod
    def limpiar():
        """Limpia completamente el leaderboard"""
        Leaderboard.objects.all().delete()
        Usuario.objects.all().update(puntajeTotal=0)
        return True
