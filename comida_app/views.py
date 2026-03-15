from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView,TemplateView
from django.urls import reverse_lazy
from django.contrib.admin.views.decorators import staff_member_required
from django.utils.decorators import method_decorator
from .models import Ingrediente, Sandwich, Pedido, DetallePedido, Cliente
from .forms import IngredienteForm, SandwichForm, DetallePedidoForm, ClienteForm, SandwichPersonalizadoForm


def index(request):
    return render(request, 'index.html', {
        'sandwiches': Sandwich.objects.all()
    })


# ─── INGREDIENTES (solo admin puede crear/editar/borrar) ────
class IngredientesListView(ListView):
    model = Ingrediente
    template_name = 'lista_ingrediente.html'
    context_object_name = "ingredientes"

@method_decorator(staff_member_required, name='dispatch')
class IngredientesCreateView(CreateView):
    model = Ingrediente
    form_class = IngredienteForm
    template_name = 'form_ingrediente.html'
    success_url = reverse_lazy("ingredientes_list")

@method_decorator(staff_member_required, name='dispatch')
class IngredientesDetailView(DetailView):
    model = Ingrediente
    template_name = 'detalle_ingrediente.html'

@method_decorator(staff_member_required, name='dispatch')
class IngredientesUpdateView(UpdateView):
    model = Ingrediente
    form_class = IngredienteForm
    template_name = 'form_ingrediente.html'
    success_url = reverse_lazy("ingredientes_list")

@method_decorator(staff_member_required, name='dispatch')
class IngredientesDeleteView(DeleteView):
    model = Ingrediente
    template_name = 'confirmar_borrar.html'
    success_url = reverse_lazy("ingredientes_list")


# ─── SANDWICHES (crear/editar/borrar solo admin) ────────────
class SandwichesListView(ListView):
    model = Sandwich
    template_name = 'lista_sandwich.html'
    context_object_name = "sandwiches"

@method_decorator(staff_member_required, name='dispatch')
class SandwichesCreateView(CreateView):
    model = Sandwich
    form_class = SandwichForm
    template_name = 'form_sandwich.html'
    success_url = reverse_lazy("sandwiches_list")

class SandwichesDetailView(DetailView):
    model = Sandwich
    template_name = 'detalle_sandwich.html'

@method_decorator(staff_member_required, name='dispatch')
class SandwichesUpdateView(UpdateView):
    model = Sandwich
    form_class = SandwichForm
    template_name = 'form_sandwich.html'
    success_url = reverse_lazy("sandwiches_list")

@method_decorator(staff_member_required, name='dispatch')
class SandwichesDeleteView(DeleteView):
    model = Sandwich
    template_name = 'confirmar_borrar.html'
    success_url = reverse_lazy("sandwiches_list")


# ─── PEDIDOS ────────────────────────────────────────────────
class PedidosCreateView(CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'form_pedido.html'

    def form_valid(self, form):
        cliente = form.save()
        pedido = Pedido.objects.create(cliente=cliente)
        self.request.session['pedido_id'] = pedido.pk
        return redirect('pedido_detalle', pk=pedido.pk)

class PedidosDetailView(DetailView):
    model = Pedido
    template_name = 'detalle_pedido.html'

class PedidosUpdateView(UpdateView):
    model = Pedido
    fields = []
    template_name = 'form_pedido.html'
    success_url = reverse_lazy("index")

class PedidosDeleteView(DeleteView):
    model = Pedido
    template_name = 'confirmar_borrar.html'
    success_url = reverse_lazy("index")


class PedidoConfirmarView(DetailView):
    model = Pedido
    template_name = 'confirmar_pedido.html'

    def post(self, request, *args, **kwargs):
        pedido = self.get_object()
        pedido.confirmado = True
        pedido.save()
        return redirect('pedido_confirmado', pk=pedido.pk)

class PedidoConfirmadoView(DetailView):
    model = Pedido
    template_name = 'pedido_confirmado.html'


# ─── DETALLE PEDIDO ─────────────────────────────────────────
class PedidoDetalleCreateView(CreateView):
    model = DetallePedido
    form_class = DetallePedidoForm
    template_name = 'form_detalle_pedido.html'

    def form_valid(self, form):
        form.instance.pedido_id = self.kwargs['order_id']
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("pedido_detalle", kwargs={"pk": self.kwargs["order_id"]})

class PedidoDetalleUpdateView(UpdateView):
    model = DetallePedido
    form_class = DetallePedidoForm
    template_name = 'form_detalle_pedido.html'

    def get_success_url(self):
        return reverse_lazy("pedido_detalle", kwargs={"pk": self.object.pedido_id})

class PedidoDetalleDeleteView(DeleteView):
    model = DetallePedido
    template_name = 'confirmar_borrar.html'

    def get_success_url(self):
        return reverse_lazy("pedido_detalle", kwargs={"pk": self.object.pedido_id})


# ─── SANDWICH PERSONALIZADO (disponible para todos) ─────────
class SandwichPersonalizadoView(CreateView):
    model = DetallePedido
    form_class = SandwichPersonalizadoForm
    template_name = 'sandwich_personalizado.html'

    def form_valid(self, form):
        pedido_id = self.request.session.get('pedido_id')
        if not pedido_id:
            return redirect('pedido_create')
        detalle = form.save(commit=False)
        detalle.pedido_id = pedido_id
        detalle.save()
        form.save_m2m()
        return redirect('pedido_detalle', pk=pedido_id)