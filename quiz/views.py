from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import HttpResponse, FileResponse
from django.db.models import Count, Sum
from .models import Usuario, Estacion, Pregunta, Opcion, Sesion, Respuesta, Leaderboard, Administrador
from .forms import AdminLoginForm, UsuarioRegistroForm, EstacionForm, PreguntaForm, OpcionFormSet
import io
from django.conf import settings


def es_administrador(user):
    """Verifica si el usuario es administrador"""
    return user.is_authenticated and (user.is_staff or hasattr(user, 'administrador'))


# ===================== VISTAS PÚBLICAS (USUARIO/VISITANTE) =====================

def index(request):
    """Página principal - Redirige al login administrativo"""
    # La página principal es solo para administradores
    return redirect('admin_login')


def registro_usuario(request, estacion_id):
    """Registro de nombre de usuario inline al iniciar quiz"""
    # Verificar que la estación existe
    try:
        estacion = Estacion.objects.get(pk=estacion_id)
    except Estacion.DoesNotExist:
        context = {
            'error_tipo': 'no_existe',
            'mensaje': 'La estación que buscas no existe.',
            'hide_navbar': True
        }
        return render(request, 'quiz/quiz_error.html', context)
    
    # Verificar que la estación está activa
    if not estacion.activa:
        context = {
            'error_tipo': 'inactiva',
            'estacion': estacion,
            'mensaje': 'Esta estación no está disponible en este momento.',
            'hide_navbar': True
        }
        return render(request, 'quiz/quiz_error.html', context)
    
    if request.method == 'POST':
        form = UsuarioRegistroForm(request.POST)
        if form.is_valid():
            # Buscar usuario existente o crear nuevo
            nombre = form.cleaned_data['nombreUsuario']
            usuario, created = Usuario.objects.get_or_create(nombreUsuario=nombre)
            
            # Guardar ID de usuario en la sesión
            request.session['usuario_id'] = usuario.id
            
            # Redirigir al quiz de la estación
            return redirect('quiz_estacion', estacion_id=estacion_id)
    else:
        form = UsuarioRegistroForm()
    
    context = {
        'form': form,
        'estacion': estacion,
        'hide_navbar': True
    }
    return render(request, 'quiz/registro_usuario.html', context)


def quiz_estacion(request, estacion_id):
    """Vista principal del quiz para una estación específica (acceso por QR)"""
    # Verificar que la estación existe
    try:
        estacion = Estacion.objects.get(pk=estacion_id)
    except Estacion.DoesNotExist:
        context = {
            'error_tipo': 'no_existe',
            'mensaje': 'La estación que buscas no existe.',
            'hide_navbar': True
        }
        return render(request, 'quiz/quiz_error.html', context)
    
    # Verificar que la estación está activa
    if not estacion.activa:
        context = {
            'error_tipo': 'inactiva',
            'estacion': estacion,
            'mensaje': 'Esta estación no está disponible en este momento.',
            'hide_navbar': True
        }
        return render(request, 'quiz/quiz_error.html', context)
    
    # Verificar si el usuario está registrado
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        # Redirigir al registro con el ID de la estación
        return redirect('registro_usuario', estacion_id=estacion_id)
    
    # Verificar que el usuario existe, si no, limpiar sesión y redirigir a registro
    try:
        usuario = Usuario.objects.get(pk=usuario_id)
    except Usuario.DoesNotExist:
        # Limpiar sesión si el usuario fue eliminado
        request.session.flush()
        return redirect('registro_usuario', estacion_id=estacion_id)
    
    # NO eliminar respuestas anteriores - mantener historial de intentos
    # El sistema guardará el mejor puntaje automáticamente al finalizar
    
    # Crear nueva sesión
    sesion = Sesion.objects.create(usuario=usuario)
    request.session['sesion_id'] = sesion.id
    
    # Obtener preguntas de la estación
    preguntas = estacion.obtenerPreguntas()
    
    if not preguntas.exists():
        # Mostrar página de error amigable para usuarios
        context = {
            'estacion': estacion,
            'error_tipo': 'sin_preguntas',
            'hide_navbar': True
        }
        return render(request, 'quiz/quiz_error.html', context)
    
    context = {
        'estacion': estacion,
        'usuario': usuario,
        'sesion': sesion,
        'total_preguntas': preguntas.count(),
        'hide_navbar': True
    }
    return render(request, 'quiz/quiz_estacion.html', context)


def quiz_pregunta(request, estacion_id, pregunta_numero):
    """Mostrar una pregunta específica del quiz"""
    # Verificar que la estación existe y está activa
    try:
        estacion = Estacion.objects.get(pk=estacion_id)
        if not estacion.activa:
            context = {
                'error_tipo': 'inactiva',
                'estacion': estacion,
                'mensaje': 'Esta estación no está disponible en este momento.',
                'hide_navbar': True
            }
            return render(request, 'quiz/quiz_error.html', context)
    except Estacion.DoesNotExist:
        context = {
            'error_tipo': 'no_existe',
            'mensaje': 'La estación que buscas no existe.',
            'hide_navbar': True
        }
        return render(request, 'quiz/quiz_error.html', context)
    usuario_id = request.session.get('usuario_id')
    sesion_id = request.session.get('sesion_id')
    
    if not usuario_id or not sesion_id:
        return redirect('registro_usuario', estacion_id=estacion_id)
    
    # Verificar que el usuario y sesión existen
    try:
        usuario = Usuario.objects.get(pk=usuario_id)
        sesion = Sesion.objects.get(pk=sesion_id)
    except (Usuario.DoesNotExist, Sesion.DoesNotExist):
        request.session.flush()
        return redirect('registro_usuario', estacion_id=estacion_id)
    
    # Obtener preguntas de la estación
    preguntas = list(estacion.obtenerPreguntas())
    
    if pregunta_numero < 1 or pregunta_numero > len(preguntas):
        return redirect('quiz_resultados', estacion_id=estacion_id)
    
    pregunta = preguntas[pregunta_numero - 1]
    opciones = pregunta.opciones.all()
    
    context = {
        'estacion': estacion,
        'pregunta': pregunta,
        'opciones': opciones,
        'pregunta_numero': pregunta_numero,
        'total_preguntas': len(preguntas),
        'usuario': usuario,
        'sesion': sesion,
        'hide_navbar': True
    }
    return render(request, 'quiz/quiz_pregunta.html', context)


def quiz_responder(request, estacion_id, pregunta_id):
    """Procesar la respuesta a una pregunta"""
    if request.method != 'POST':
        return redirect('quiz_estacion', estacion_id=estacion_id)
    
    sesion_id = request.session.get('sesion_id')
    if not sesion_id:
        return redirect('registro_usuario', estacion_id=estacion_id)
    
    # Verificar que la sesión existe
    try:
        sesion = Sesion.objects.get(pk=sesion_id)
    except Sesion.DoesNotExist:
        request.session.flush()
        return redirect('registro_usuario', estacion_id=estacion_id)
    pregunta = get_object_or_404(Pregunta, pk=pregunta_id)
    opcion_id = request.POST.get('opcion_id')
    tiempo_agotado_sin_respuesta = request.POST.get('tiempo_agotado_sin_respuesta')
    
    # Caso especial: tiempo agotado sin respuesta
    if tiempo_agotado_sin_respuesta:
        # Crear respuesta incorrecta con opción None (tiempo agotado)
        respuesta = Respuesta.objects.create(
            sesion=sesion,
            pregunta=pregunta,
            opcion=None  # Sin opción = respuesta incorrecta
        )
        respuesta.puntajeEstacion = 0
        respuesta.save()
        
        # Guardar en sesión para mostrar retroalimentación
        request.session['ultima_respuesta'] = {
            'correcta': False,
            'opcion_id': None,
            'pregunta_id': pregunta.id,
            'puntos': 0,
            'tiempo_agotado': True
        }
        
        return redirect('quiz_retroalimentacion', estacion_id=estacion_id, pregunta_id=pregunta_id)
    
    if not opcion_id:
        messages.error(request, 'Debes seleccionar una opción.')
        return redirect('quiz_pregunta', estacion_id=estacion_id, pregunta_numero=request.POST.get('pregunta_numero', 1))
    
    opcion = get_object_or_404(Opcion, pk=opcion_id)
    
    # Crear respuesta
    respuesta = Respuesta.objects.create(
        sesion=sesion,
        pregunta=pregunta,
        opcion=opcion
    )
    respuesta.calcularPuntos()
    
    # Guardar resultado en la sesión para mostrar retroalimentación
    request.session['ultima_respuesta'] = {
        'correcta': opcion.esCorrecta,
        'opcion_id': opcion.id,
        'pregunta_id': pregunta.id,
        'puntos': respuesta.puntajeEstacion,
        'tiempo_agotado': False
    }
    
    return redirect('quiz_retroalimentacion', estacion_id=estacion_id, pregunta_id=pregunta_id)


def quiz_retroalimentacion(request, estacion_id, pregunta_id):
    """Mostrar retroalimentación inmediata de la respuesta"""
    ultima_respuesta = request.session.get('ultima_respuesta')
    if not ultima_respuesta:
        return redirect('quiz_estacion', estacion_id=estacion_id)
    
    estacion = get_object_or_404(Estacion, pk=estacion_id)
    pregunta = get_object_or_404(Pregunta, pk=pregunta_id)
    opciones = pregunta.opciones.all()
    opcion_seleccionada_id = ultima_respuesta.get('opcion_id')
    
    # Obtener número de pregunta actual
    preguntas = list(estacion.obtenerPreguntas())
    pregunta_numero = next((i + 1 for i, p in enumerate(preguntas) if p.id == pregunta.id), 1)
    
    context = {
        'estacion': estacion,
        'pregunta': pregunta,
        'opciones': opciones,
        'opcion_seleccionada_id': opcion_seleccionada_id,
        'correcta': ultima_respuesta.get('correcta'),
        'puntos': ultima_respuesta.get('puntos'),
        'pregunta_numero': pregunta_numero,
        'total_preguntas': len(preguntas),
        'es_ultima': pregunta_numero >= len(preguntas),
        'tiempo_agotado': ultima_respuesta.get('tiempo_agotado', False),
        'hide_navbar': True
    }
    
    return render(request, 'quiz/quiz_retroalimentacion.html', context)


def quiz_resultados(request, estacion_id):
    """Mostrar resultados finales del quiz de una estación"""
    sesion_id = request.session.get('sesion_id')
    if not sesion_id:
        return redirect('quiz_estacion', estacion_id=estacion_id)
    
    estacion = get_object_or_404(Estacion, pk=estacion_id)
    
    # Verificar que la sesión existe
    try:
        sesion = Sesion.objects.get(pk=sesion_id)
        usuario = sesion.usuario
    except Sesion.DoesNotExist:
        request.session.flush()
        return redirect('quiz_estacion', estacion_id=estacion_id)
    
    # Obtener respuestas de esta sesión para esta estación
    respuestas = Respuesta.objects.filter(
        sesion=sesion,
        pregunta__estacion=estacion
    )
    
    total_preguntas = respuestas.count()
    aciertos = respuestas.filter(opcion__esCorrecta=True).count()
    puntaje_estacion = respuestas.aggregate(Sum('puntajeEstacion'))['puntajeEstacion__sum'] or 0
    porcentaje = (aciertos / total_preguntas * 100) if total_preguntas > 0 else 0
    
    # Actualizar puntaje total del usuario al finalizar el quiz
    usuario.actualizarPuntajeTotal()
    
    # Actualizar leaderboard (solo usuarios con puntaje > 0)
    if Usuario.objects.filter(puntajeTotal__gt=0).exists():
        usuarios_top = Usuario.objects.filter(puntajeTotal__gt=0).order_by('-puntajeTotal', 'fechaRegistro')[:10]
        Leaderboard.objects.all().delete()
        for idx, usr in enumerate(usuarios_top, start=1):
            Leaderboard.objects.create(usuario=usr, posicion=idx)
    
    context = {
        'estacion': estacion,
        'usuario': usuario,
        'total_preguntas': total_preguntas,
        'aciertos': aciertos,
        'puntaje_estacion': puntaje_estacion,
        'puntaje_total': usuario.puntajeTotal,
        'porcentaje': round(porcentaje, 1),
        'hide_navbar': True
    }
    
    # Limpiar sesión
    if 'ultima_respuesta' in request.session:
        del request.session['ultima_respuesta']
    
    return render(request, 'quiz/quiz_resultados.html', context)


def leaderboard_publico(request):
    """Vista pública del leaderboard para usuarios/visitantes"""
    # Obtener solo usuarios con puntaje mayor a 0, ordenados por puntaje (descendente) y fecha de registro (ascendente)
    # Si hay empate en puntaje, queda primero quien se registró antes
    usuarios = Usuario.objects.filter(puntajeTotal__gt=0).order_by('-puntajeTotal', 'fechaRegistro')
    
    context = {
        'usuarios': usuarios,
        'hide_navbar': True
    }
    return render(request, 'quiz/leaderboard_publico.html', context)


# ===================== VISTAS ADMINISTRATIVAS =====================

def admin_login_view(request):
    """Login para administradores"""
    if request.user.is_authenticated and es_administrador(request.user):
        return redirect('admin_dashboard')
    
    if request.method == 'POST':
        form = AdminLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            
            if user is not None and es_administrador(user):
                login(request, user)
                return redirect('admin_dashboard')
            else:
                messages.error(request, 'No tienes permisos de administrador.')
    else:
        form = AdminLoginForm()
    
    return render(request, 'quiz/admin_login.html', {'form': form})


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_logout_view(request):
    """Logout para administradores"""
    logout(request)
    return redirect('admin_login')


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_dashboard(request):
    """Panel principal de administración con leaderboard"""
    import socket
    
    estaciones = Estacion.objects.annotate(num_preguntas=Count('preguntas'))
    usuarios = Usuario.objects.all().count()
    sesiones = Sesion.objects.all().count()
    preguntas_total = Pregunta.objects.filter(activa=True).count()
    
    # Detectar IP actual del servidor
    def obtener_ip_local():
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(0.1)
            s.connect(('8.8.8.8', 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return request.get_host().split(':')[0]
    
    server_ip = obtener_ip_local()
    server_port = getattr(settings, 'SERVER_PORT', '8000')
    
    # Actualizar y obtener leaderboard (solo usuarios con puntaje > 0)
    if Usuario.objects.filter(puntajeTotal__gt=0).exists():
        leaderboard = Leaderboard.objects.select_related('usuario').filter(usuario__puntajeTotal__gt=0).order_by('posicion')[:10]
        if not leaderboard:
            # Si no hay entradas, crearlas (solo usuarios con puntaje > 0)
            usuarios_top = Usuario.objects.filter(puntajeTotal__gt=0).order_by('-puntajeTotal', 'fechaRegistro')[:10]
            for idx, usuario in enumerate(usuarios_top, start=1):
                Leaderboard.objects.create(usuario=usuario, posicion=idx)
            leaderboard = Leaderboard.objects.select_related('usuario').filter(usuario__puntajeTotal__gt=0).order_by('posicion')[:10]
    else:
        leaderboard = []
    
    context = {
        'estaciones': estaciones,
        'total_estaciones': estaciones.count(),
        'total_usuarios': usuarios,
        'total_sesiones': sesiones,
        'total_preguntas': preguntas_total,
        'leaderboard': leaderboard,
        'server_ip': server_ip,
        'server_port': server_port
    }
    return render(request, 'quiz/admin_dashboard.html', context)


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_estaciones(request):
    """Listar estaciones"""
    import socket
    
    estaciones = Estacion.objects.annotate(num_preguntas=Count('preguntas')).order_by('-fechaRegistro')
    
    # Detectar IP actual del servidor
    def obtener_ip_local():
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(0.1)
            s.connect(('8.8.8.8', 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return request.get_host().split(':')[0]
    
    server_ip = obtener_ip_local()
    server_port = getattr(settings, 'SERVER_PORT', '8000')
    
    context = {
        'estaciones': estaciones,
        'server_ip': server_ip,
        'server_port': server_port
    }
    return render(request, 'quiz/admin_estaciones.html', context)


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_estacion_crear(request):
    """Crear nueva estación"""
    if request.method == 'POST':
        form = EstacionForm(request.POST)
        if form.is_valid():
            estacion = form.save()
            estacion.generarQR(request)
            messages.success(request, f'Estación "{estacion.nombre}" creada exitosamente.')
            return redirect('admin_estaciones')
    else:
        form = EstacionForm()
    
    return render(request, 'quiz/admin_estacion_form.html', {'form': form, 'accion': 'Crear'})


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_estacion_editar(request, estacion_id):
    """Editar estación existente"""
    estacion = get_object_or_404(Estacion, pk=estacion_id)
    
    if request.method == 'POST':
        form = EstacionForm(request.POST, instance=estacion)
        if form.is_valid():
            estacion = form.save()
            messages.success(request, f'Estación "{estacion.nombre}" actualizada exitosamente.')
            return redirect('admin_estaciones')
    else:
        form = EstacionForm(instance=estacion)
    
    return render(request, 'quiz/admin_estacion_form.html', {'form': form, 'accion': 'Editar', 'estacion': estacion})


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_estacion_eliminar(request, estacion_id):
    """Eliminar estación"""
    estacion = get_object_or_404(Estacion, pk=estacion_id)
    
    if request.method == 'POST':
        confirmacion = request.POST.get('confirmacion')
        if confirmacion == 'ELIMINAR':
            nombre = estacion.nombre
            estacion.delete()
            messages.success(request, f'Estación "{nombre}" eliminada exitosamente.')
            return redirect('admin_estaciones')
        else:
            messages.error(request, 'Debes escribir "ELIMINAR" para confirmar la eliminación.')
    
    return render(request, 'quiz/admin_estacion_eliminar.html', {'estacion': estacion})


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_estacion_qr(request, estacion_id):
    """Descargar código QR de una estación (siempre regenera con IP actual)"""
    estacion = get_object_or_404(Estacion, pk=estacion_id)
    
    # Regenerar QR con la IP actual
    estacion.generarQR(request)
    
    try:
        return FileResponse(estacion.codigoQR.open('rb'), content_type='image/png')
    except:
        messages.error(request, 'No se pudo generar el código QR.')
        return redirect('admin_estaciones')


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_regenerar_qrs(request):
    """Regenerar todos los códigos QR con la IP actual"""
    if request.method == 'POST':
        estaciones = Estacion.objects.all()
        count = 0
        for estacion in estaciones:
            estacion.generarQR(request)
            count += 1
        messages.success(request, f'Se regeneraron {count} códigos QR exitosamente.')
        return redirect('admin_estaciones')
    
    return redirect('admin_estaciones')


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_preguntas(request):
    """Listar todas las preguntas"""
    estacion_id = request.GET.get('estacion')
    
    if estacion_id:
        preguntas = Pregunta.objects.filter(estacion_id=estacion_id).select_related('estacion').order_by('-fechaCreacion')
        estacion_filtro = get_object_or_404(Estacion, pk=estacion_id)
    else:
        preguntas = Pregunta.objects.select_related('estacion').order_by('-fechaCreacion')
        estacion_filtro = None
    
    estaciones = Estacion.objects.all().order_by('nombre')
    
    context = {
        'preguntas': preguntas,
        'estaciones': estaciones,
        'estacion_filtro': estacion_filtro
    }
    return render(request, 'quiz/admin_preguntas.html', context)


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_pregunta_crear(request):
    """Crear nueva pregunta con opciones"""
    # Obtener estación desde parámetro GET si viene de editar estación
    estacion_id = request.GET.get('estacion')
    estacion = None
    redirect_to_estacion = False
    
    if estacion_id:
        try:
            estacion = Estacion.objects.get(pk=estacion_id)
            redirect_to_estacion = True
        except Estacion.DoesNotExist:
            pass
    
    if request.method == 'POST':
        form = PreguntaForm(request.POST, request.FILES)
        formset = OpcionFormSet(request.POST)
        
        if form.is_valid() and formset.is_valid():
            pregunta = form.save()
            formset.instance = pregunta
            opciones = formset.save()
            
            # Validar que haya al menos una opción correcta
            if not any(opcion.esCorrecta for opcion in opciones):
                messages.error(request, 'Debes marcar al menos una opción como correcta.')
                pregunta.delete()
            else:
                messages.success(request, 'Pregunta creada exitosamente.')
                # Redirigir a editar estación si vino de ahí
                if redirect_to_estacion and estacion:
                    return redirect('admin_estacion_editar', estacion_id=estacion.id)
                return redirect('admin_preguntas')
    else:
        # Si hay estación preseleccionada, establecerla en el formulario
        if estacion:
            form = PreguntaForm(initial={'estacion': estacion})
        else:
            form = PreguntaForm()
        formset = OpcionFormSet()
    
    return render(request, 'quiz/admin_pregunta_form.html', {
        'form': form,
        'formset': formset,
        'accion': 'Crear',
        'estacion_preseleccionada': estacion,
        'redirect_to_estacion': redirect_to_estacion
    })


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_pregunta_editar(request, pregunta_id):
    """Editar pregunta existente"""
    pregunta = get_object_or_404(Pregunta, pk=pregunta_id)
    
    if request.method == 'POST':
        form = PreguntaForm(request.POST, request.FILES, instance=pregunta)
        formset = OpcionFormSet(request.POST, instance=pregunta)
        
        if form.is_valid() and formset.is_valid():
            pregunta = form.save()
            opciones = formset.save()
            
            # Validar que haya al menos una opción correcta
            if not pregunta.opciones.filter(esCorrecta=True).exists():
                messages.error(request, 'Debes marcar al menos una opción como correcta.')
            else:
                messages.success(request, 'Pregunta actualizada exitosamente.')
                # Redirigir a editar estación si viene de ahí
                from_estacion = request.GET.get('from_estacion')
                if from_estacion:
                    return redirect('admin_estacion_editar', estacion_id=pregunta.estacion.id)
                return redirect('admin_preguntas')
    else:
        form = PreguntaForm(instance=pregunta)
        formset = OpcionFormSet(instance=pregunta)
    
    # Verificar si viene de editar estación
    from_estacion = request.GET.get('from_estacion')
    
    return render(request, 'quiz/admin_pregunta_form.html', {
        'form': form,
        'formset': formset,
        'accion': 'Editar',
        'pregunta': pregunta,
        'estacion_preseleccionada': pregunta.estacion if from_estacion else None,
        'redirect_to_estacion': bool(from_estacion)
    })


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_pregunta_eliminar(request, pregunta_id):
    """Eliminar pregunta"""
    pregunta = get_object_or_404(Pregunta, pk=pregunta_id)
    estacion_id = pregunta.estacion.id
    from_estacion = request.GET.get('from_estacion')
    
    if request.method == 'POST':
        confirmacion = request.POST.get('confirmacion')
        if confirmacion == 'ELIMINAR':
            texto = pregunta.texto[:50]
            pregunta.delete()
            messages.success(request, f'Pregunta eliminada exitosamente.')
            # Redirigir a editar estación si viene de ahí
            if from_estacion:
                return redirect('admin_estacion_editar', estacion_id=estacion_id)
            return redirect('admin_preguntas')
        else:
            messages.error(request, 'Debes escribir "ELIMINAR" para confirmar la eliminación.')
    
    return render(request, 'quiz/admin_pregunta_eliminar.html', {
        'pregunta': pregunta,
        'from_estacion': from_estacion
    })


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_leaderboard(request):
    """Ver y gestionar leaderboard"""
    leaderboard = Leaderboard.objects.select_related('usuario').order_by('posicion')
    return render(request, 'quiz/admin_leaderboard.html', {'leaderboard': leaderboard})


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_leaderboard_limpiar(request):
    """Limpiar leaderboard"""
    if request.method == 'POST':
        confirmacion = request.POST.get('confirmacion')
        if confirmacion == 'ELIMINAR':
            Leaderboard.limpiar()
            messages.success(request, 'Leaderboard limpiado exitosamente.')
            return redirect('admin_leaderboard')
        else:
            messages.error(request, 'Debes escribir "ELIMINAR" para limpiar el leaderboard.')
    
    return render(request, 'quiz/admin_leaderboard_limpiar.html')


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_usuarios(request):
    """Ver listado de usuarios"""
    usuarios = Usuario.objects.all().order_by('-puntajeTotal', 'fechaRegistro')
    total_usuarios = usuarios.count()
    
    context = {
        'usuarios': usuarios,
        'total_usuarios': total_usuarios,
    }
    
    return render(request, 'quiz/admin_usuarios.html', context)


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_usuarios_limpiar(request):
    """Limpiar todos los usuarios y sus datos asociados"""
    if request.method == 'POST':
        confirmacion = request.POST.get('confirmacion')
        if confirmacion == 'ELIMINAR':
            # Contar antes de eliminar
            total_usuarios = Usuario.objects.count()
            total_sesiones = Sesion.objects.count()
            total_respuestas = Respuesta.objects.count()
            
            # Eliminar en cascada: respuestas -> sesiones -> leaderboard -> usuarios
            Respuesta.objects.all().delete()
            Sesion.objects.all().delete()
            Leaderboard.objects.all().delete()
            Usuario.objects.all().delete()
            
            messages.success(request, f'Se eliminaron {total_usuarios} usuarios, {total_sesiones} sesiones y {total_respuestas} respuestas exitosamente.')
            return redirect('admin_usuarios')
        else:
            messages.error(request, 'Debes escribir "ELIMINAR TODO" para limpiar los usuarios.')
    
    # Contar registros para mostrar en la página
    total_usuarios = Usuario.objects.count()
    total_sesiones = Sesion.objects.count()
    total_respuestas = Respuesta.objects.count()
    total_leaderboard = Leaderboard.objects.count()
    
    context = {
        'total_usuarios': total_usuarios,
        'total_sesiones': total_sesiones,
        'total_respuestas': total_respuestas,
        'total_leaderboard': total_leaderboard,
    }
    
    return render(request, 'quiz/admin_usuarios_limpiar.html', context)


@login_required(login_url='admin_login')
@user_passes_test(es_administrador, login_url='admin_login')
def admin_estadisticas(request):
    """Ver estadísticas generales del sistema"""
    total_usuarios = Usuario.objects.count()
    total_sesiones = Sesion.objects.count()
    total_respuestas = Respuesta.objects.count()
    total_estaciones = Estacion.objects.filter(activa=True).count()
    total_preguntas = Pregunta.objects.filter(activa=True).count()
    
    # Estación más popular
    estacion_popular = Pregunta.objects.values('estacion__nombre').annotate(
        total=Count('respuesta')
    ).order_by('-total').first()
    
    context = {
        'total_usuarios': total_usuarios,
        'total_sesiones': total_sesiones,
        'total_respuestas': total_respuestas,
        'total_estaciones': total_estaciones,
        'total_preguntas': total_preguntas,
        'estacion_popular': estacion_popular
    }
    return render(request, 'quiz/admin_estadisticas.html', context)
