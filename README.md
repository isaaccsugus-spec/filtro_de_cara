



# 🌌 Filtro Gargola — Filtro facial en tiempo real
> **Aplicación cero-cloud para superposición local y privada**
>
> *Partícula de invisibilidad: superponiendo máscaras en tu equipo, sin subir datos a la nube.*

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Matrices-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Local](https://img.shields.io/badge/Local-100%25-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

<br/>

**[Inicio Rápido](#inicio-rápido)** • **[Características](#características-principales)** • **[Arquitectura](#arquitectura-del-sistema)** • **[Guía de Uso](#instalaci%C3%B3n-y-ejecuci%C3%B3n)**

</div>

---

> [!IMPORTANT]
> Asegúrate de que `gargola.png` es un PNG con canal alfa (4 canales). Si no, la mezcla alfa fallará.

---

## ¿Por qué Filtro Gargola?

Filtro Gargola es una demo diseñada para ser ligera, privada y fácil de personalizar. Usa técnicas simples y robustas para posicionar una máscara PNG (con transparencia) sobre la cabeza detectada por la webcam.

### Tres objetivos principales

1. Privacidad: todo el procesamiento se hace localmente.
2. Simplicidad: dependencias mínimas (OpenCV + NumPy).
3. Flexibilidad: fácil de adaptar a otras máscaras o sistemas de detección.

---

## Arquitectura del sistema


```mermaid
graph LR
    A[Webcam] --> B[Captura de fotograma]
    B --> C["Detección de rostro (Haar Cascade)"]
    C --> D["Cálculo de posición y escala"]
    D --> E["Redimensionado de gargola.png"]
    E --> F["Mezcla alfa y render"]
    F --> G["Ventana de salida"]
```

---

## Qué hace

- Detecta rostros con OpenCV (Haar Cascade) y estima una posición aproximada de la frente.
- Escala y posiciona una imagen PNG con canal alfa (`gargola.png`) sobre la cabeza en tiempo real.
- Gestiona recortes y mezcla alfa para integrar la máscara sin artefactos cuando la máscara sale de los bordes del frame.

---

## Características principales

- Código modular y comentado para facilitar ajustes.
- Requiere solo OpenCV y NumPy.
- Pensado para uso en local; fácil de portar a soluciones más avanzadas (MediaPipe, modelos ML, etc.).

---

## Requisitos

- Python 3.10 o superior
- Webcam funcional
- Archivo `gargola.png` (PNG con canal alfa) en la raíz del proyecto

Recomendación: tener drivers de cámara actualizados y, si buscas rendimiento, una versión optimizada de OpenCV.

---

## Instalación y ejecución

### Inicio rápido

```powershell
git clone https://github.com/isaaccsugus-spec/gargoyle-cv.git
cd gargoyle-cv

python -m venv .venv
.\.venv\\Scripts\\activate
pip install --no-cache-dir opencv-python numpy
python main.py
```

Pulsa `q` para cerrar la ventana.

---

## Empaquetado en Windows (.exe)

```powershell
pip install pyinstaller
pyinstaller --onefile --windowed main.py
# Copia gargola.png a dist/ después de compilar
```

---

## Solución de problemas

- Webcam no detectada: prueba otros índices en `cv2.VideoCapture(0)` (0, 1, 2...).
- `gargola.png` no se ve o lanza error: confirma que la imagen tiene 4 canales (BGRA) y que el archivo existe en la raíz.
- Baja tasa de frames: reduce la resolución de la cámara o el tamaño de la máscara.

---

## Estructura recomendada

- `main.py` — Código principal
- `gargola.png` — Máscara PNG con transparencia
- `readme.md` — Documentación

---

## Contacto

Si quieres colaborar o necesitas ayuda:

- Email: sugussanchez31@gmail.com
- GitHub: @isaaccsugus-spec

---
