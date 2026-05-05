#| file: code/pyqgis/distance.py

from qgis.core import (
    QgsDistanceArea,
    QgsPointXY,
    QgsCoordinateReferenceSystem,
    QgsProject
)

san_francisco = (37.7749, -122.4194)
new_york = (40.661, -73.944)

d = QgsDistanceArea()

d.setSourceCrs(
    QgsCoordinateReferenceSystem("EPSG:4326"),
    QgsProject.instance().transformContext()
)

d.setEllipsoid(6378137.0, 6356752.314245)

lat1, lon1 = san_francisco
lat2, lon2 = new_york

point1 = QgsPointXY(lon1, lat1)
point2 = QgsPointXY(lon2, lat2)

distance = d.measureLine(point1, point2)

print(distance / 1000)