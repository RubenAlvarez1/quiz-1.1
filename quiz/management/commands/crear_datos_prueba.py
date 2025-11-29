from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from quiz.models import Administrador, Estacion, Pregunta, Opcion, Usuario


class Command(BaseCommand):
    help = 'Crea datos de prueba iniciales para el sistema'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=== Creando Datos de Prueba ===\n'))

        # 1. Crear superusuario si no existe
        if not User.objects.filter(username='admin').exists():
            user = User.objects.create_superuser(
                username='admin',
                email='admin@museo.cl',
                password='admin123'
            )
            self.stdout.write(self.style.SUCCESS('✓ Superusuario creado: admin / admin123'))
            
            # Crear registro de administrador
            Administrador.objects.create(
                user=user,
                email='admin@museo.cl'
            )
            self.stdout.write(self.style.SUCCESS('✓ Administrador registrado en el sistema'))
        else:
            self.stdout.write(self.style.WARNING('- Superusuario "admin" ya existe'))

        # 2. Crear estaciones de ejemplo
        estaciones_data = [
            {
                'nombre': 'Estación de Fauna',
                'descripcion': 'Descubre la fauna nativa de Chile y sus características únicas.',
            },
            {
                'nombre': 'Estación de Flora',
                'descripcion': 'Conoce la diversidad de plantas y vegetación de nuestro país.',
            },
            {
                'nombre': 'Estación de Etnias',
                'descripcion': 'Explora la rica cultura de los pueblos originarios de Chile.',
            },
        ]

        self.stdout.write('\n=== Creando Estaciones ===')
        for est_data in estaciones_data:
            estacion, created = Estacion.objects.get_or_create(
                nombre=est_data['nombre'],
                defaults={'descripcion': est_data['descripcion']}
            )
            if created:
                # Generar código QR
                try:
                    estacion.generarQR()
                    self.stdout.write(self.style.SUCCESS(f'✓ Creada: {estacion.nombre}'))
                except:
                    self.stdout.write(self.style.WARNING(f'✓ Creada: {estacion.nombre} (QR pendiente)'))
            else:
                self.stdout.write(self.style.WARNING(f'- Ya existe: {estacion.nombre}'))

        # 3. Crear preguntas de ejemplo para Estación de Fauna
        self.stdout.write('\n=== Creando Preguntas de Ejemplo ===')
        
        try:
            fauna = Estacion.objects.get(nombre='Estación de Fauna')

            preguntas_fauna = [
                {
                    'texto': '¿Cuál es el ave nacional de Chile?',
                    'puntos': 10,
                    'opciones': [
                        {'texto': 'Cóndor', 'correcta': True},
                        {'texto': 'Águila', 'correcta': False},
                        {'texto': 'Halcón', 'correcta': False},
                        {'texto': 'Búho', 'correcta': False},
                    ]
                },
                {
                    'texto': '¿Qué animal marino es característico de las costas chilenas?',
                    'puntos': 10,
                    'opciones': [
                        {'texto': 'Lobo marino', 'correcta': True},
                        {'texto': 'Oso polar', 'correcta': False},
                        {'texto': 'Morsa', 'correcta': False},
                        {'texto': 'Manatí', 'correcta': False},
                    ]
                },
                {
                    'texto': '¿Cuál es el felino más grande de América del Sur presente en Chile?',
                    'puntos': 10,
                    'opciones': [
                        {'texto': 'Puma', 'correcta': True},
                        {'texto': 'Jaguar', 'correcta': False},
                        {'texto': 'Gato montés', 'correcta': False},
                        {'texto': 'Ocelote', 'correcta': False},
                    ]
                },
            ]

            for p_data in preguntas_fauna:
                pregunta, created = Pregunta.objects.get_or_create(
                    estacion=fauna,
                    texto=p_data['texto'],
                    defaults={'puntos': p_data['puntos']}
                )
                
                if created:
                    for op_data in p_data['opciones']:
                        Opcion.objects.create(
                            pregunta=pregunta,
                            texto=op_data['texto'],
                            esCorrecta=op_data['correcta']
                        )
                    self.stdout.write(self.style.SUCCESS(f'✓ Pregunta creada: {p_data["texto"][:50]}...'))
                else:
                    self.stdout.write(self.style.WARNING(f'- Ya existe: {p_data["texto"][:50]}...'))
        except Estacion.DoesNotExist:
            self.stdout.write(self.style.ERROR('Error: Estación de Fauna no encontrada'))

        # 4. Crear usuario de prueba
        self.stdout.write('\n=== Creando Usuario de Prueba ===')
        usuario, created = Usuario.objects.get_or_create(
            nombreUsuario='VisitantePrueba',
            defaults={'puntajeTotal': 30}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'✓ Usuario creado: {usuario.nombreUsuario}'))
        else:
            self.stdout.write(self.style.WARNING(f'- Ya existe: {usuario.nombreUsuario}'))

        self.stdout.write('\n' + '='*50)
        self.stdout.write(self.style.SUCCESS('\n📋 RESUMEN:'))
        self.stdout.write(f'   Estaciones: {Estacion.objects.count()}')
        self.stdout.write(f'   Preguntas: {Pregunta.objects.count()}')
        self.stdout.write(f'   Usuarios: {Usuario.objects.count()}')
        
        self.stdout.write(self.style.SUCCESS('\n🔐 CREDENCIALES DE ADMINISTRADOR:'))
        self.stdout.write('   Usuario: admin')
        self.stdout.write('   Contraseña: admin123')
        
        self.stdout.write(self.style.SUCCESS('\n🌐 URLs:'))
        self.stdout.write('   Panel Admin: http://localhost:8000/admin/login/')
        self.stdout.write('   Página Principal: http://localhost:8000/')
        self.stdout.write('   Django Admin: http://localhost:8000/admin/')
        
        self.stdout.write(self.style.SUCCESS('\n✅ ¡Sistema listo para usar!'))
