from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np
from sklearn.cluster import KMeans

imagen_original = None
imagen_clasificada = None

def cargar_imagen():
    global imagen_original

    ruta = filedialog.askopenfilename(
        filetypes=[("Imágenes", "*.jpg *.jpeg *.png *.bmp")]
    )

    if ruta:
        imagen_original = Image.open(ruta).convert("RGB")

        vista = imagen_original.copy()
        vista.thumbnail((300, 300))

        foto = ImageTk.PhotoImage(vista)
        lbl_original.config(image=foto)
        lbl_original.image = foto

def clasificar_automatico():
    global imagen_original, imagen_clasificada

    if imagen_original is None:
        messagebox.showwarning("Aviso", "Seleccione una imagen primero")
        return

    img = np.array(imagen_original)
    alto, ancho, canales = img.shape

    pixeles = img.reshape((-1, 3))

    # Número de grupos de colores/texturas
    k = 4

    modelo = KMeans(n_clusters=k, random_state=0, n_init=10)
    etiquetas = modelo.fit_predict(pixeles)

    colores = modelo.cluster_centers_.astype(np.uint8)

    resultado = colores[etiquetas]
    resultado = resultado.reshape((alto, ancho, 3))

    imagen_clasificada = Image.fromarray(resultado.astype(np.uint8))

    vista = imagen_clasificada.copy()
    vista.thumbnail((300, 300))

    foto = ImageTk.PhotoImage(vista)
    lbl_clasificada.config(image=foto)
    lbl_clasificada.image = foto

    messagebox.showinfo("Listo", "Colores registrados y clasificados automáticamente")

def guardar():
    if imagen_clasificada is None:
        messagebox.showwarning("Aviso", "Primero clasifique la imagen")
        return

    ruta = filedialog.asksaveasfilename(
        defaultextension=".jpg",
        filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png")]
    )

    if ruta:
        imagen_clasificada.save(ruta)
        messagebox.showinfo("Éxito", "Imagen guardada correctamente")

ventana = Tk()
ventana.title("Clasificación Automática de Colores")
ventana.geometry("850x520")

Button(ventana, text="Cargar Imagen", command=cargar_imagen).pack(pady=10)
Button(ventana, text="Clasificar Automáticamente", command=clasificar_automatico).pack(pady=10)
Button(ventana, text="Guardar Resultado", command=guardar).pack(pady=10)

frame = Frame(ventana)
frame.pack()

lbl_original = Label(frame, text="Imagen Original")
lbl_original.grid(row=0, column=0, padx=20)

lbl_clasificada = Label(frame, text="Imagen Clasificada")
lbl_clasificada.grid(row=0, column=1, padx=20)

ventana.mainloop()