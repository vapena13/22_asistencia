#| file: code/pyqgis/message_bar_warning.py

from qgis.core import Qgis

iface.messageBar().pushMessage(
    "Advertencia",
    "Este mensaje se muestra como advertencia durante 5 segundos.",
    level=Qgis.Warning,
    duration=5
)