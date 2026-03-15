from django import forms
from .models import Ingrediente, Sandwich, DetallePedido, Cliente

class IngredienteForm(forms.ModelForm):
    class Meta:
        model = Ingrediente
        fields = ['nombre', 'categoria', 'precio']


class SandwichForm(forms.ModelForm):
    ingredientes = forms.ModelMultipleChoiceField(
        queryset=Ingrediente.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    class Meta:
        model = Sandwich
        fields = ['nombre', 'precio_base', 'ingredientes', 'imagen', 'tipo']


class ClienteForm(forms.ModelForm):  # ✅ nuevo
    class Meta:
        model = Cliente
        fields = ['nombre', 'telefono', 'direccion', 'email']
        widgets = {
            'nombre':    forms.TextInput(attrs={'placeholder': 'Tu nombre completo'}),
            'telefono':  forms.TextInput(attrs={'placeholder': '+56 9 1234 5678'}),
            'direccion': forms.TextInput(attrs={'placeholder': 'Calle, número, comuna'}),
            'email':     forms.EmailInput(attrs={'placeholder': 'correo@ejemplo.com'}),
        }


class DetallePedidoForm(forms.ModelForm):
    extras = forms.ModelMultipleChoiceField(
        queryset=Ingrediente.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    class Meta:
        model = DetallePedido
        fields = ['sandwich', 'cantidad', 'extras', 'observacion']


class SandwichPersonalizadoForm(forms.ModelForm):  # ✅ nuevo - paso a paso
    pan = forms.ModelChoiceField(
        queryset=Ingrediente.objects.filter(categoria='PAN'),
        widget=forms.RadioSelect, label="Elige tu pan"
    )
    proteina = forms.ModelChoiceField(
        queryset=Ingrediente.objects.filter(categoria='PROTEINA'),
        widget=forms.RadioSelect, label="Elige tu proteína"
    )
    vegetales = forms.ModelMultipleChoiceField(
        queryset=Ingrediente.objects.filter(categoria='VEGETAL'),
        widget=forms.CheckboxSelectMultiple, label="Elige tus vegetales",
        required=False
    )
    salsas = forms.ModelMultipleChoiceField(
        queryset=Ingrediente.objects.filter(categoria='SALSA'),
        widget=forms.CheckboxSelectMultiple, label="Elige tus salsas",
        required=False
    )
    queso = forms.ModelMultipleChoiceField(
        queryset=Ingrediente.objects.filter(categoria='QUESO'),
        widget=forms.CheckboxSelectMultiple, label="Elige si quieres queso",
        required=False
    )
    class Meta:
        model = DetallePedido
        fields = ['pan', 'proteina', 'vegetales', 'salsas', 'cantidad', 'observacion']