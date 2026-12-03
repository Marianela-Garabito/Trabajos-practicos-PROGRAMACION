
from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

imagen = Image.open('images.jpg')
imagen = np.array(imagen)

dimensiones = np.shape(imagen)

fil = dimensiones[0]
col = dimensiones[1]


# Rotacion 90 grados a la izquierda
rotada_izquierda = []

for j in range(col-1, -1, -1):
    nueva_fila = []
    for i in range(fil):
        nueva_fila.append(imagen[i][j])
    rotada_izquierda.append(nueva_fila)


# Rotacion 180 grados
rotada_180 = []

for i in range(fil-1, -1, -1):
    nueva_fila = []
    for j in range(col-1, -1, -1):
        nueva_fila.append(imagen[i][j])
    rotada_180.append(nueva_fila)


# Mostrar imagen original
plt.imshow(imagen, cmap="gray")
plt.title("Imagen original")
plt.show()


# Mostrar imagen rotada 90 grados a la izquierda
plt.imshow(rotada_izquierda, cmap="gray")
plt.title("Rotacion 90 grados izquierda")
plt.show()


# Mostrar imagen rotada 180 grados
plt.imshow(rotada_180, cmap="gray")
plt.title("Rotacion 180 grados")
plt.show()
