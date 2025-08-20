# app_portafolio/views.py

from django.shortcuts import render

# Create your views here.
def inicio(request):
    return render(request, 'inicio.html')

def acerca_de_mi(request):
    return render(request, 'acerca_de_mi.html')

def proyectos(request):
    mis_proyectos = [
        {'titulo':'Crud postres con foto en Django',
         'ruta_imagen':'images/crud-postres.jpeg',}, # Se cambió 'ruta_imgen' por 'ruta_imagen' para consistencia
        {'titulo':'Crud de Alumnos con Django',
         'ruta_imagen':'images/crud-alumnos.jpeg',},
        {'titulo':'Gestor de ordenes con Django',
         'ruta_imagen':'images/gestor-ordenes.jpeg',},
    ]
    context = {'proyectos': mis_proyectos}
    return render(request, 'proyectos.html', context)

def experiencia_laboral(request):
    experiencia = [
        {'institucion': 'Cbtis 128', # Se cambió 'preparatoria' por 'institucion' para ser más genérico
         'puesto': 'Programacion',  # Se cambió 'carrera' por 'puesto'
         'fecha_inicio': '2020',
         'fecha_fin': '2023'},
        {'institucion': 'Conalep I Juarez',
         'puesto': 'Informatica',
         'fecha_inicio': '2018',
         'fecha_fin': '2020'},
    ]
    context = {'experiencia': experiencia}
    return render(request, 'experiencia_laboral.html', context)

# Vistas adicionales para que las URLs funcionen sin errores
def certificados(request):
    # Aquí podrías agregar lógica para certificados si quisieras en el futuro
    return render(request, 'certificados.html')

def contacto(request):
    # Aquí podrías agregar lógica para contacto si quisieras en el futuro
    return render(request, 'contacto.html')