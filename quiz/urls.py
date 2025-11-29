from django.urls import path
from . import views

urlpatterns = [
    # Rutas públicas (usuarios/visitantes acceden por QR)
    path('', views.index, name='index'),  # Redirige a login admin
    path('registro/<int:estacion_id>/', views.registro_usuario, name='registro_usuario'),
    path('quiz/estacion/<int:estacion_id>/', views.quiz_estacion, name='quiz_estacion'),
    path('quiz/estacion/<int:estacion_id>/pregunta/<int:pregunta_numero>/', views.quiz_pregunta, name='quiz_pregunta'),
    path('quiz/estacion/<int:estacion_id>/responder/<int:pregunta_id>/', views.quiz_responder, name='quiz_responder'),
    path('quiz/estacion/<int:estacion_id>/retroalimentacion/<int:pregunta_id>/', views.quiz_retroalimentacion, name='quiz_retroalimentacion'),
    path('quiz/estacion/<int:estacion_id>/resultados/', views.quiz_resultados, name='quiz_resultados'),
    path('leaderboard/', views.leaderboard_publico, name='leaderboard_publico'),
    
    # Rutas administrativas (específicas primero, genéricas después)
    path('admin/login/', views.admin_login_view, name='admin_login'),
    path('admin/logout/', views.admin_logout_view, name='admin_logout'),
    
    # Gestión de estaciones
    path('admin/estaciones/', views.admin_estaciones, name='admin_estaciones'),
    path('admin/estaciones/crear/', views.admin_estacion_crear, name='admin_estacion_crear'),
    path('admin/estaciones/regenerar-qrs/', views.admin_regenerar_qrs, name='admin_regenerar_qrs'),
    path('admin/estaciones/<int:estacion_id>/editar/', views.admin_estacion_editar, name='admin_estacion_editar'),
    path('admin/estaciones/<int:estacion_id>/eliminar/', views.admin_estacion_eliminar, name='admin_estacion_eliminar'),
    path('admin/estaciones/<int:estacion_id>/qr/', views.admin_estacion_qr, name='admin_estacion_qr'),
    
    # Gestión de preguntas
    path('admin/preguntas/', views.admin_preguntas, name='admin_preguntas'),
    path('admin/preguntas/crear/', views.admin_pregunta_crear, name='admin_pregunta_crear'),
    path('admin/preguntas/<int:pregunta_id>/editar/', views.admin_pregunta_editar, name='admin_pregunta_editar'),
    path('admin/preguntas/<int:pregunta_id>/eliminar/', views.admin_pregunta_eliminar, name='admin_pregunta_eliminar'),
    
    # Gestión de leaderboard
    path('admin/leaderboard/', views.admin_leaderboard, name='admin_leaderboard'),
    path('admin/leaderboard/limpiar/', views.admin_leaderboard_limpiar, name='admin_leaderboard_limpiar'),
    
    # Gestión de usuarios
    path('admin/usuarios/', views.admin_usuarios, name='admin_usuarios'),
    path('admin/usuarios/limpiar/', views.admin_usuarios_limpiar, name='admin_usuarios_limpiar'),
    
    # Estadísticas
    path('admin/estadisticas/', views.admin_estadisticas, name='admin_estadisticas'),
    
    # Dashboard (debe ir al final para no capturar las rutas anteriores)
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
]
