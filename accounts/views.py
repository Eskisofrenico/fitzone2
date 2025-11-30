from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from classes.models import GymClass
from .forms import CustomUserCreationForm

def register_manager(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = True
            user.save()
            
            # Obtener o crear el grupo Gestores
            group, created = Group.objects.get_or_create(name='Gestores')
            
            # Si el grupo es nuevo, asignar los permisos
            if created:
                content_type = ContentType.objects.get_for_model(GymClass)
                permissions = Permission.objects.filter(
                    content_type=content_type,
                    codename__in=['add_gymclass', 'change_gymclass', 'delete_gymclass', 'view_gymclass']
                )
                group.permissions.set(permissions)
            
            # Asignar el usuario al grupo
            user.groups.add(group)
            
            login(request, user)
            return redirect('admin:index')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register_manager.html', {'form': form})

def register_client(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = True
            user.save()
            
            # Obtener o crear el grupo Clientes
            group, created = Group.objects.get_or_create(name='Clientes')
            
            # Si el grupo es nuevo, asignar los permisos
            if created:
                content_type = ContentType.objects.get_for_model(GymClass)
                permissions = Permission.objects.filter(
                    content_type=content_type,
                    codename__in=['view_gymclass']
                )
                group.permissions.set(permissions)
            
            # Asignar el usuario al grupo
            user.groups.add(group)
            
            login(request, user)
            return redirect('admin:index')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register_client.html', {'form': form})
