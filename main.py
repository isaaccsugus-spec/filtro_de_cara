import cv2
import numpy as np

# utilizao el detector de caras de OpenCV (Haar Cascade)
import cv2
haar_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
face_cascade = cv2.CascadeClassifier(haar_path)



# Función para aplicar la máscara con canal alfa para poder eliminar el fondo de la gárgola y que se vea transparente
def aplicar_mascara_alfa(fondo, mascara_png, x, y):
    h_fondo, w_fondo = fondo.shape[:2]
    h_masc, w_masc = mascara_png.shape[:2]

    # Calcular de los limites
    x1, x2 = max(0, int(x)), min(w_fondo, int(x + w_masc))
    y1, y2 = max(0, int(y)), min(h_fondo, int(y + h_masc))

    # Recortar la máscara si está fuera de los bordes
    masc_x1 = max(0, int(-x))
    masc_x2 = masc_x1 + (x2 - x1)
    masc_y1 = max(0, int(-y))
    masc_y2 = masc_y1 + (y2 - y1)

    if x1 >= x2 or y1 >= y2:
        return fondo

    mascara_recortada = mascara_png[masc_y1:masc_y2, masc_x1:masc_x2]
    fondo_recortado = fondo[y1:y2, x1:x2]

    # Extraer el canal alfa (transparencia) y crear la inversa
    alfa = mascara_recortada[:, :, 3] / 255.0
    alfa_inversa = 1.0 - alfa

    # Mezclar los canales BGR
    for c in range(3):
        fondo_recortado[:, :, c] = (alfa * mascara_recortada[:, :, c] +
                                    alfa_inversa * fondo_recortado[:, :, c])

    fondo[y1:y2, x1:x2] = fondo_recortado
    return fondo


img_gargola = cv2.imread('gargola.png', cv2.IMREAD_UNCHANGED)

if img_gargola is None or img_gargola.shape[2] != 4:
    print("Error: No se encontró 'gargola.png' o no tiene canal de transparencia (Alpha).")
    exit()

# Iniciar la cámara
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break


    frame = cv2.flip(frame, 1)

    # Detectecion de caras con hard cascade
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))

    for (x, y, w, h) in faces:
        # Punto central superior (frente aproximada)
        center_x = x + w // 2
        #posicion
        center_y = y + int(h * 0.15)
        #ancho
        nuevo_ancho = int(w * 4)

        proporcion = img_gargola.shape[0] / img_gargola.shape[1]
        nuevo_alto = int(nuevo_ancho * proporcion)

        gargola_redimensionada = cv2.resize(img_gargola, (nuevo_ancho, nuevo_alto), interpolation=cv2.INTER_AREA)

        offset_x = center_x - (nuevo_ancho // 2)
        offset_y = center_y - (nuevo_alto // 2)+70

        frame = aplicar_mascara_alfa(frame, gargola_redimensionada, offset_x, offset_y)

    cv2.imshow('Filtro Gargola AXION', frame)

    # Pulsar 'q' para salir
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()