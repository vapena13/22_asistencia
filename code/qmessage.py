#| eval: false

# -------------------------
# Instanciación y configuración
# -------------------------

# Generación de un objeto de la clase QMessageBox
mb = QMessageBox()

# Definición del contenido textual del diálogo
mb.setText('Click OK to confirm')

# -------------------------
# Configuración de botones y lógica
# -------------------------

# setStandardButtons(): Define los botones disponibles mediante el uso de 
# constantes de enumeración. Se aplica el operador bitwise OR (|) para 
# combinar múltiples opciones en una sola instrucción.
mb.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)

# exec(): Ejecuta el diálogo de forma modal, bloqueando el hilo principal 
# hasta que el usuario realice una acción. Devuelve un valor entero 
# correspondiente al botón presionado.
return_value = mb.exec()

# Evaluación de la respuesta mediante comparación con constantes de clase
if return_value == QMessageBox.Ok:
    print('You pressed OK')
elif return_value == QMessageBox.Cancel:
    print('You pressed Cancel')