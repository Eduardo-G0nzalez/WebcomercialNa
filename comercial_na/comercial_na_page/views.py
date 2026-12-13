from .models import Producto, Mensaje
from django.shortcuts import render, get_object_or_404, redirect
from .forms import ContactForm
from django.contrib import messages
import requests
from django.conf import settings
from collections import OrderedDict

# Create your views here.
def home(request):
    return render(request, 'index.html')

def home_view(request):
    productos = Producto.objects.all()

    qs = (Producto.objects
          .exclude(categoria__isnull=True)
          .exclude(categoria__exact="")
          .order_by('categoria', 'id'))

    un_producto_por_categoria = OrderedDict()
    for p in qs:
        # setdefault mantiene el primero que aparece por cada categoría
        un_producto_por_categoria.setdefault(p.categoria, p)

    productos_por_categoria = list(un_producto_por_categoria.values())

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            asunto = form.cleaned_data['asunto']
            message = form.cleaned_data['message']

            Mensaje.objects.create(
                nombre=name,
                email=email,
                asunto=asunto,
                mensaje=message
            )

            cuerpo = f"""
            Nombre: {name}
            Correo: {email}
            Asunto: {asunto}

            Mensaje:
            {message}
            """

            response = requests.post(
                "https://api.resend.com/emails",
                headers={
                    "Authorization": f"Bearer {settings.RESEND_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "from": settings.RESEND_FROM_EMAIL,
                    "to": [settings.RESEND_TO_EMAIL],
                    "subject": f"[Formulario de contacto] {asunto}",
                    "text": cuerpo,
                },
            )

            if response.status_code in [200, 202]:
                return redirect('mensaje_enviado')

            else:
                messages.error(request, 'Error al enviar el correo. Intenta más tarde.')
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = ContactForm()

    return render(
        request,
        'index.html',
        {
            'productos': productos,  # si lo usas en otra sección
            'productos_por_categoria': productos_por_categoria,  # 👈 úsalo en el carrusel
            'form': form,
        }
    )

def producto_detalle(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            asunto = form.cleaned_data['asunto']
            message = form.cleaned_data['message']

            # Guardar en la base de datos
            Mensaje.objects.create(
                nombre=name,
                email=email,
                asunto=asunto,
                mensaje=message
            )

            # Enviar correo vía Resend
            cuerpo = f"""
            Nombre: {name}
            Correo: {email}
            Asunto: {asunto}

            Mensaje:
            {message}
            """

            response = requests.post(
                "https://api.resend.com/emails",
                headers={
                    "Authorization": f"Bearer {settings.RESEND_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "from": settings.RESEND_FROM_EMAIL,
                    "to": [settings.RESEND_TO_EMAIL],
                    "subject": f"[Formulario de contacto] {asunto}",
                    "text": cuerpo,
                },
            )

            if response.status_code in [200, 202]:
                return redirect('mensaje_enviado')  # ✅ Redirección a página de confirmación
            else:
                messages.error(request, 'Error al enviar el correo. Intenta más tarde.')
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = ContactForm()

    return render(request, 'producto.html', {
        'producto': producto,
        'form': form
    })

def productos_view(request):
    productos = Producto.objects.all()
    
    categorias = sorted(set(producto.categoria for producto in productos if producto.categoria))

    categoria_filtrada = request.GET.get('categoria')
    if categoria_filtrada:
        productos = productos.filter(categoria=categoria_filtrada)

    context = {
        'productos': productos,
        'categorias': categorias,
        'categoria_activa': categoria_filtrada
    }
    return render(request, 'productos.html', context)

def contacto_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            asunto = form.cleaned_data['asunto']
            message = form.cleaned_data['message']

            cuerpo = f"""
            Nombre: {name}
            Correo: {email}
            Asunto: {asunto}

            Mensaje:
            {message}
            """

            # Envío a través de la API de Resend
            response = requests.post(
                "https://api.resend.com/emails",
                headers={
                    "Authorization": f"Bearer {settings.RESEND_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "from": settings.RESEND_FROM_EMAIL,
                    "to": [settings.RESEND_TO_EMAIL],
                    "subject": f"[Formulario de contacto] {asunto}",
                    "text": cuerpo,
                },
            )

            if response.status_code == 200 or response.status_code == 202:
                messages.success(request, 'Tu mensaje ha sido enviado con éxito.')
                return redirect('contacto')
            else:
                messages.error(request, 'Error al enviar el correo. Intenta más tarde.')
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = ContactForm()

    return render(request, 'contacto.html', {'form': form})

def mensaje_enviado_view(request):
    return render(request, 'mensaje_enviado.html')