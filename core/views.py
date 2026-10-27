from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout, authenticate, login
from .forms import CustomUserCreationForm

# Función para identificar cuál de los 4 roles tiene el usuario actual (Punto B.8)
def obtener_rol_usuario(user):
    if not user.is_authenticated:
        return 'Visitante'
    if user.is_superuser or user.groups.filter(name='Administrador').exists():
        return 'Administrador'
    if user.groups.filter(name='Gestor').exists():
        return 'Gestor'
    return 'Usuario'

# Vista de la página de inicio
def home(request):
    rol = obtener_rol_usuario(request.user)
    return render(request, 'core/home.html', {'rol': rol})

# Vista protegida: envía el catálogo de videojuegos de PS5 y sus categorías (Video 1 + Punto B.8)
@login_required
def products(request):
    rol = obtener_rol_usuario(request.user)

    # Categorías disponibles en el catálogo
    categorias = [
        'Acción y Aventura',
        'Battle Royale',
        'Sandbox y Supervivencia',
        'Supervivencia y Drama'
    ]

    # Lista de videojuegos de PS5 con su portada, categoría y sinopsis
    videojuegos = [
        {
            'titulo': 'God of War Ragnarök',
            'plataforma': 'PS5',
            'categoria': 'Acción y Aventura',
            'imagen': 'https://cdn.akamai.steamstatic.com/steam/apps/2322010/header.jpg',
            'sinopsis': 'Kratos y Atreus deben viajar a cada uno de los Nueve Reinos en busca de respuestas mientras las fuerzas asgardianas de Odín se preparan para la batalla profetizada que supondrá el fin del mundo.'
        },
        {
            'titulo': 'Fortnite',
            'plataforma': 'PS5',
            'categoria': 'Battle Royale',
            'imagen': 'https://cdn2.unrealengine.com/social-image-chapter4-s3-3840x2160-d35912cc25ad.jpg',
            'sinopsis': 'Lánzate a la isla y compite para ser el último jugador o escuadrón en pie. Construye estructuras, explora mapas dinámicos y disfruta de modos como Cero Construcción y eventos en vivo.'
        },
        {
            'titulo': 'Minecraft',
            'plataforma': 'PS5',
            'categoria': 'Sandbox y Supervivencia',
            'imagen': 'https://image.api.playstation.com/vulcan/ap/rnd/202407/0401/670c294ded3baf4fa11068db2ec6758c63f7daeb266a35a1.png',
            'sinopsis': 'Explora mundos infinitos generados por bloques y construye desde la cabaña más sencilla hasta el castillo más grandioso. Sobrevive a las criaturas nocturnas, recolecta recursos y vence al Dragón del End.'
        },
        {
            'titulo': 'God of War 4 (2018)',
            'plataforma': 'PS5 / PS4',
            'categoria': 'Acción y Aventura',
            'imagen': 'https://cdn.akamai.steamstatic.com/steam/apps/1593500/header.jpg',
            'sinopsis': 'Tras dejar atrás su venganza contra los dioses del Olimpo, Kratos vive ahora en el reino de las deidades y los monstruos nórdicos, donde deberá enseñar a su hijo Atreus a sobrevivir y controlar su ira.'
        },
        {
            'titulo': 'The Last of Us Part I',
            'plataforma': 'PS5',
            'categoria': 'Supervivencia y Drama',
            'imagen': 'https://cdn.akamai.steamstatic.com/steam/apps/1888930/header.jpg',
            'sinopsis': 'En una civilización devastada por una pandemia fúngica donde los infectados y los supervivientes proliferan sin ley, Joel es contratado para sacar a escondidas a Ellie, una joven de 14 años, de una zona de cuarentena militar.'
        }
    ]

    contexto = {
        'rol': rol,
        'categorias': categorias,
        'videojuegos': videojuegos
    }
    return render(request, 'core/products.html', contexto)

# Vista para cerrar sesión (Video 1)
def exit(request):
    logout(request)
    return redirect('home')

# Vista para registrar un nuevo usuario y loguearlo automáticamente (Video 2)
def register(request):
    data = {
        'form': CustomUserCreationForm()
    }

    if request.method == 'POST':
        user_creation_form = CustomUserCreationForm(data=request.POST)

        if user_creation_form.is_valid():
            user_creation_form.save()

            # Autenticación e inicio de sesión automático tras registrarse
            username = user_creation_form.cleaned_data['username']
            password = user_creation_form.cleaned_data['password1']
            user = authenticate(username=username, password=password)
            login(request, user)

            return redirect('home')
        else:
            data['form'] = user_creation_form

    return render(request, 'registration/register.html', data)