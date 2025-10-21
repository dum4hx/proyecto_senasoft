from django.shortcuts import render, redirect
from .models import Usuarios, TipoIdentificacion
from .forms import FormUsuarios
from django.contrib import messages

def inicio(request):
    return render(request, 'inicio.html')

def crear_usuario(request):
    
    form = FormUsuarios()
    
    if request.method == 'POST':
        form = FormUsuarios(request.POST)
        
        if form.is_valid():
            numero = form.cleaned_data['numero_identificacion']
            print(f'La cedula es: {numero}')
            if Usuarios.objects.filter(numero_identificacion=numero).exists():
                form.add_error('numero_identificacion', 'El numero de identificacion ya esta registrado')
            else: 
                form.save()
                messages.success(request, 'Usuario creado correctamente')
                return redirect('/')
    else:
        form = FormUsuarios()
        
    context = {'form': form}
    
    return render(request, 'form_usuario.html', context)


