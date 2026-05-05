#| eval: false

# -------------------------
# Referencia a la fuente de datos
# -------------------------

# Obtención de la referencia a la capa activa en el panel de control
layer = iface.activeLayer()

# -------------------------
# Gestión de transacciones mediante GUI
# -------------------------

# vectorLayerTools().startEditing(): Habilita el modo de edición.
# A diferencia de invocar el método nativo sobre la capa, esta función notifica al 
# entorno gráfico (iface), activando indicadores visuales como el icono de lápiz 
# en el panel de capas y habilitando los botones de edición correspondientes.
iface.vectorLayerTools().startEditing(layer)

# -------------------------
# Modificación del esquema tabular
# -------------------------

# Eliminación de la columna ubicada en la segunda posición (índice 1).
# La modificación se registra en el búfer de edición en memoria RAM.
layer.deleteAttribute(1)

# -------------------------
# Cierre interactivo de la transacción
# -------------------------

# vectorLayerTools().stopEditing(): Solicita la finalización de la edición.
# Este método despliega un cuadro de diálogo nativo de QGIS que interrumpe el flujo 
# y solicita confirmación explícita al usuario para guardar, descartar o cancelar 
# los cambios estructurales antes de alterar el archivo físico.
iface.vectorLayerTools().stopEditing(layer)