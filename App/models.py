from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class TipoIdentificacion(models.Model):
    
    idTipoIdentificacion = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateField(auto_now_add=True)
    fecha_actualizacion = models.DateField(auto_now=True)
    
    class Meta:
        verbose_name = 'Tipo_Identificacion'
        verbose_name_plural = 'Tipos_Identificacion'
        db_table = 'Tipos_Identificacion'
        
    def __str__(self):
        return self.nombre

class Usuarios(models.Model):
    
    idUsuario = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=None, null=True)
    nombre = models.CharField(max_length=50)
    contraseña = models.CharField(max_length=128)
    numero_identificacion = models.CharField(max_length=50)
    fk_tipo_identificacion = models.ForeignKey(TipoIdentificacion, on_delete=models.CASCADE)
    celular = models.CharField(max_length=20)
    correo = models.EmailField(unique=True)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateField(auto_now_add=True)
    fecha_actualizacion = models.DateField(auto_now=True)
    
    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        db_table = 'Usuarios'
        
    def __str__(self):
        return f"{self.nombre} - {self.numero_identificacion}"
    
@receiver(post_save, sender=Usuarios)
def crear_usuario_user(sender, instance, created, **kwargs):
    """
    Cada vez que se cree un Usuario, se genera un User asociado automáticamente.
    """
    if created and not instance.user:
        # Creamos el username = nombre
        username = instance.nombre
        # Password = numero de identificacion
        password = instance.contraseña

        # Creamos el usuario en Django
        user = User.objects.create_user(
            username=username,
            password=password
        )

        # Asociamos el user al paciente y guardamos
        instance.user = user
        instance.save()
