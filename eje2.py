from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np

ruta_imagen = None
imagen_original = None
imagen_suavizada = None

def cargar_imagen():
    global ruta_imagen, imagen_original

    ruta_imagen = filedialog.askopenfilename(
        filetypes=[("Imágenes", "*.jpg *.jpeg *.png *.bmp")]
    )

    if ruta_imagen:
        imagen_original = Image.open(ruta_imagen).convert("RGB")

        vista = imagen_original.copy()
        vista.thumbnail((300, 300))

        foto = ImageTk.PhotoImage(vista)

        lbl_original.config(image=foto)
        lbl_original.image = foto


def suavizar():
    global imagen_original, imagen_suavizada

    if imagen_original is None:
        messagebox.showwarning(
            "Aviso",
            "Seleccione una imagen primero"
        )
        return

    img = np.array(imagen_original)

    suavizada = np.copy(img)

    alto, ancho, canales = img.shape

    # Tamaño de ventana 11x11
    radio = 5

    for y in range(radio, alto - radio):
        for x in range(radio, ancho - radio):

            ventana = img[
                y-radio:y+radio+1,
                x-radio:x+radio+1
            ]

            promedio = np.mean(
                ventana,
                axis=(0, 1)
            )

            suavizada[y, x] = promedio

    imagen_suavizada = Image.fromarray(
        suavizada.astype(np.uint8)
    )

    vista = imagen_suavizada.copy()
    vista.thumbnail((300, 300))

    foto = ImageTk.PhotoImage(vista)

    lbl_suavizada.config(image=foto)
    lbl_suavizada.image = foto

    messagebox.showinfo(
        "Proceso terminado",
        "Suavizado aplicado correctamente"
    )


def guardar():
    global imagen_suavizada

    if imagen_suavizada is None:
        messagebox.showwarning(
            "Aviso",
            "Primero aplique el filtro"
        )
        return

    ruta = filedialog.asksaveasfilename(
        defaultextension=".jpg",
        filetypes=[
            ("JPEG", "*.jpg"),
            ("PNG", "*.png")
        ]
    )

    if ruta:
        imagen_suavizada.save(ruta)

        messagebox.showinfo(
            "Éxito",
            "Imagen guardada correctamente"
        )


# Ventana principal
ventana = Tk()

ventana.title("Filtro de Suavizado 11x11")
ventana.geometry("850x550")

Button(
    ventana,
    text="Cargar Imagen",
    command=cargar_imagen
).pack(pady=10)

Button(
    ventana,
    text="Aplicar Suavizado",
    command=suavizar
).pack(pady=10)

Button(
    ventana,
    text="Guardar Resultado",
    command=guardar
).pack(pady=10)

frame = Frame(ventana)
frame.pack()

lbl_original = Label(
    frame,
    text="Imagen Original"
)

lbl_original.grid(
    row=0,
    column=0,
    padx=20
)

lbl_suavizada = Label(
    frame,
    text="Imagen Suavizada"
)

lbl_suavizada.grid(
    row=0,
    column=1,
    padx=20
)

ventana.mainloop()