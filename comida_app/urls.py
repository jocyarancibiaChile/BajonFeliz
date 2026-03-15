from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # CRUD Ingredientes
    path('ingredientes/', views.IngredientesListView.as_view(), name='ingredientes_list'),
    path('ingredientes/nuevo', views.IngredientesCreateView.as_view(), name='ingredientes_create'),
    path('ingredientes/<int:pk>', views.IngredientesDetailView.as_view(), name='ingredientes_detail'),
    path('ingredientes/<int:pk>/editar', views.IngredientesUpdateView.as_view(), name='ingredientes_update'),
    path('ingredientes/<int:pk>/borrar', views.IngredientesDeleteView.as_view(), name='ingredientes_delete'),

    # CRUD Sandwich
    path('sandwiches/', views.SandwichesListView.as_view(), name='sandwiches_list'),
    path('sandwiches/nuevo', views.SandwichesCreateView.as_view(), name='sandwiches_create'),
    path('sandwiches/<int:pk>', views.SandwichesDetailView.as_view(), name='sandwiches_detail'),
    path('sandwiches/<int:pk>/editar', views.SandwichesUpdateView.as_view(), name='sandwiches_update'),
    path('sandwiches/<int:pk>/borrar', views.SandwichesDeleteView.as_view(), name='sandwiches_delete'),

    # Pedidos
    path('pedidos/nuevo', views.PedidosCreateView.as_view(), name='pedido_create'),
    path('pedidos/<int:pk>', views.PedidosDetailView.as_view(), name='pedido_detalle'),
    path('pedidos/<int:pk>/editar', views.PedidosUpdateView.as_view(), name='pedido_update'),
    path('pedidos/<int:pk>/borrar', views.PedidosDeleteView.as_view(), name='pedido_delete'),
    path('pedidos/<int:pk>/confirmar', views.PedidoConfirmarView.as_view(), name='pedido_confirmar'),
    path('pedidos/<int:pk>/confirmado', views.PedidoConfirmadoView.as_view(), name='pedido_confirmado'),    

    # Detalle Pedido
    path('pedidos/<int:order_id>/items/nuevo', views.PedidoDetalleCreateView.as_view(), name='pedido_detalle_create'),  # ✅ faltaba
    path('pedidos/<int:order_id>/items/<int:pk>/editar', views.PedidoDetalleUpdateView.as_view(), name='pedido_detalle_update'),
    path('pedidos/<int:order_id>/items/<int:pk>/borrar', views.PedidoDetalleDeleteView.as_view(), name='pedido_detalle_delete'),

    # Sandwich personalizado
    path('sandwiches/personalizado/', views.SandwichPersonalizadoView.as_view(), name='sandwich_personalizado'),  # ✅ agregada /
]