from django.db import models

class Ingrediente(models.Model):
    class Category(models.TextChoices):
        PAN = "PAN", "Pan"
        QUESO = "QUESO", "Queso"
        SALSA = "SALSA", "Salsa"
        VEGETAL = "VEGETAL", "Vegetal"
        PROTEINA = "PROTEINA", "Proteina"
        EXTRA = "EXTRA", "Extra"

    nombre = models.CharField(max_length=50, unique=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    categoria = models.CharField(max_length=50, choices=Category.choices)

    def __str__(self):
        return f"{self.nombre} (+{self.precio})"


class Sandwich(models.Model):
    class Tipo(models.TextChoices):
        CASA = "CASA", "De la Casa"
        PERSONALIZADO = "PERSONALIZADO", "Personalizado"

    nombre = models.CharField(max_length=50, unique=True)
    precio_base = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    ingredientes = models.ManyToManyField(Ingrediente, blank=True, related_name="sandwich_de_ingrediente")
    imagen = models.ImageField(upload_to='sandwiches/', blank=True, null=True)
    tipo = models.CharField(max_length=20, choices=Tipo.choices, default=Tipo.CASA)  # ✅ nuevo

    def __str__(self):
        return f"{self.nombre} (${self.precio_base})"


class Cliente(models.Model):  # ✅ nuevo
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=255)
    email = models.EmailField()

    def __str__(self):
        return f"{self.nombre} - {self.telefono}"


class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, related_name="pedidos")
    created_at = models.DateTimeField(auto_now_add=True)
    confirmado = models.BooleanField(default=False)  # ✅ nuevo

    def total(self):
        return sum(item.total_por_fila() for item in self.items.all())

    def __str__(self):
        return f"Pedido #{self.id} — {self.cliente}"


class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, related_name="items", on_delete=models.CASCADE)
    sandwich = models.ForeignKey(Sandwich, on_delete=models.PROTECT, null=True, blank=True)
    cantidad = models.PositiveIntegerField(default=1)
    extras = models.ManyToManyField(Ingrediente, related_name="extras_en_pedidos", blank=True)
    observacion = models.CharField(max_length=255, blank=True)

    # Para sandwiches personalizados paso a paso ✅
    pan = models.ForeignKey(Ingrediente, on_delete=models.SET_NULL, null=True, blank=True, related_name="pedidos_pan")
    proteina = models.ForeignKey(Ingrediente, on_delete=models.SET_NULL, null=True, blank=True, related_name="pedidos_proteina")
    vegetales = models.ManyToManyField(Ingrediente, blank=True, related_name="pedidos_vegetales")
    salsas = models.ManyToManyField(Ingrediente, blank=True, related_name="pedidos_salsas")

    def precio_unitario(self):
        if self.sandwich and self.sandwich.tipo == "CASA":
            total_extras = sum(i.precio for i in self.extras.all())
            return self.sandwich.precio_base + total_extras
        else:
            # Sandwich personalizado: suma ingredientes elegidos
            ingredientes = []
            if self.pan: ingredientes.append(self.pan.precio)
            if self.proteina: ingredientes.append(self.proteina.precio)
            ingredientes += [i.precio for i in self.vegetales.all()]
            ingredientes += [i.precio for i in self.salsas.all()]
            return sum(ingredientes)

    def total_por_fila(self):
        return self.precio_unitario() * self.cantidad

    def __str__(self):
        if self.sandwich:
            return f"{self.cantidad} x {self.sandwich.nombre}"
        return f"{self.cantidad} x Sandwich Personalizado"