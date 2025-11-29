from django.contrib import admin
from .models import Usuario, Administrador, Estacion, Pregunta, Opcion, Sesion, Respuesta, Leaderboard


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('nombreUsuario', 'puntajeTotal', 'fechaRegistro')
    search_fields = ('nombreUsuario',)
    list_filter = ('fechaRegistro',)
    ordering = ('-puntajeTotal', '-fechaRegistro')


@admin.register(Administrador)
class AdministradorAdmin(admin.ModelAdmin):
    list_display = ('user', 'email')
    search_fields = ('user__username', 'email')


class OpcionInline(admin.TabularInline):
    model = Opcion
    extra = 4
    min_num = 2


@admin.register(Estacion)
class EstacionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'activa', 'fechaRegistro', 'fechaModificacion')
    search_fields = ('nombre', 'descripcion')
    list_filter = ('activa', 'fechaRegistro')
    readonly_fields = ('codigoQR', 'fechaRegistro', 'fechaModificacion')


@admin.register(Pregunta)
class PreguntaAdmin(admin.ModelAdmin):
    list_display = ('texto_corto', 'estacion', 'puntos', 'activa', 'fechaCreacion')
    search_fields = ('texto', 'estacion__nombre')
    list_filter = ('estacion', 'activa', 'fechaCreacion')
    inlines = [OpcionInline]
    
    def texto_corto(self, obj):
        return obj.texto[:50] + '...' if len(obj.texto) > 50 else obj.texto
    texto_corto.short_description = 'Pregunta'


@admin.register(Opcion)
class OpcionAdmin(admin.ModelAdmin):
    list_display = ('texto', 'pregunta', 'esCorrecta')
    search_fields = ('texto', 'pregunta__texto')
    list_filter = ('esCorrecta', 'pregunta__estacion')


@admin.register(Sesion)
class SesionAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'fecha', 'posicion')
    search_fields = ('usuario__nombreUsuario',)
    list_filter = ('fecha',)
    ordering = ('-fecha',)


@admin.register(Respuesta)
class RespuestaAdmin(admin.ModelAdmin):
    list_display = ('sesion', 'pregunta_corta', 'opcion_corta', 'puntajeEstacion', 'fechaRespuesta')
    search_fields = ('sesion__usuario__nombreUsuario', 'pregunta__texto')
    list_filter = ('fechaRespuesta', 'pregunta__estacion')
    
    def pregunta_corta(self, obj):
        return obj.pregunta.texto[:30] + '...' if len(obj.pregunta.texto) > 30 else obj.pregunta.texto
    pregunta_corta.short_description = 'Pregunta'
    
    def opcion_corta(self, obj):
        return obj.opcion.texto[:30] + '...' if len(obj.opcion.texto) > 30 else obj.opcion.texto
    opcion_corta.short_description = 'Opción'


@admin.register(Leaderboard)
class LeaderboardAdmin(admin.ModelAdmin):
    list_display = ('posicion', 'usuario', 'puntaje_usuario', 'fecha')
    search_fields = ('usuario__nombreUsuario',)
    list_filter = ('fecha',)
    ordering = ('posicion',)
    
    def puntaje_usuario(self, obj):
        return obj.usuario.puntajeTotal
    puntaje_usuario.short_description = 'Puntaje'
