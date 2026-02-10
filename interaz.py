# import tkinter as tk
# from tkinter import filedialog, messagebox
# import os
# import re

# # --- Lógica de procesamiento de ZPL (tu código anterior, sin cambios) ---
# def adaptar_qr_y_reacomodar_componentes(
#     txt, nueva_pos, nuevo_tam_qr, espacio_extra=50,
#     nueva_pos_cuadro=None, nueva_pos_letra=None
# ):
#     """
#     Modifica posición y tamaño del bloque QR y mueve el resto de elementos para evitar solapamientos.
#     Además, si se especifica, modifica la posición del cuadrado negro y la letra sin cambiar su contenido.
#     No afecta líneas separadoras ni textos grandes fuera del recuadro pequeño.
#     """
#     etiquetas = re.findall(r'(\^XA.*?\^XZ)', txt, re.DOTALL)
#     nuevas_etiquetas = []

#     for etiqueta in etiquetas:
#         qr_match = re.search(r'(\^FX  QR Code  \^FS)(.*?)(\^FX)', etiqueta, re.DOTALL)
#         if not qr_match:
#             nuevas_etiquetas.append(etiqueta)
#             continue

#         fx_inicio, bloque_qr, fx_fin = qr_match.groups()
#         nueva_x, nueva_y = nueva_pos
#         mod_width, escala = nuevo_tam_qr

#         # Modificar QR
#         bloque_qr = re.sub(r'\^FO\d+,\d+(?=.*?BQN)', f'^FO{nueva_x},{nueva_y}', bloque_qr)
#         bloque_qr = re.sub(r'\^BY\d+,\d*,\d*', f'^BY{mod_width},2,0', bloque_qr)
#         bloque_qr = re.sub(r'\^BQN,\d+,\d+', f'^BQN,2,{escala}', bloque_qr)

#         altura_qr_aprox = mod_width * escala * 21 # Esto es una aproximación, ajusta si es necesario
#         fin_y_qr = nueva_y + altura_qr_aprox + espacio_extra

#         resto = etiqueta[qr_match.end():]

#         def mover_fo_y(m):
#             x, y = int(m.group(1)), int(m.group(2))
#             if y >= nueva_y: # Solo mover elementos que están por debajo o en la misma altura del QR
#                 y_original_relativa_a_qr = y - nueva_y
#                 y_nueva_absoluta = fin_y_qr + y_original_relativa_a_qr
#                 return f'^FO{x},{y_nueva_absoluta}'
#             return f'^FO{x},{y}'


#         resto_mod = re.sub(r'\^FO(\d+),(\d+)', mover_fo_y, resto)

#         etiqueta_mod = etiqueta[:qr_match.start()] + fx_inicio + bloque_qr + fx_fin + resto_mod

#         # Mover el recuadro pequeño ^GB105,40,40^FS (cuadro negro) sin afectar líneas horizontales
#         if nueva_pos_cuadro:
#             etiqueta_mod = re.sub(
#                 r'(\^FO)\d+,\d+(\^GB105,40,40\^FS)',
#                 lambda m: f"{m.group(1)}{nueva_pos_cuadro[0]},{nueva_pos_cuadro[1]}{m.group(2)}",
#                 etiqueta_mod
#             )

#         # Mover solo la letra pequeña que sigue al recuadro pequeño (sin cambiar contenido)
#         if nueva_pos_letra:
#             # Esta expresión regular busca un ^FO, luego ignora los números,
#             # y busca el patrón ^A0N,35,35 y el ^FB con el contenido que es una letra.
#             etiqueta_mod = re.sub(
#                 r'(\^FO)\d+,\d+(\^A0N,35,35\s*\^FB105,1,0,C\^FR\^FD.{1,3}\^FS)',
#                 lambda m: f"{m.group(1)}{nueva_pos_letra[0]},{nueva_pos_letra[1]}{m.group(2)}",
#                 etiqueta_mod,
#                 flags=re.DOTALL
#             )

#         nuevas_etiquetas.append(etiqueta_mod)

#     return ''.join(nuevas_etiquetas)

# # --- Funciones de la Interfaz ---

# def seleccionar_y_procesar_archivo():
#     """
#     Permite al usuario seleccionar un archivo, lo procesa, y luego pide dónde guardarlo.
#     """
#     filepath = filedialog.askopenfilename(
#         title="Selecciona el archivo ZPL para optimizar",
#         filetypes=[("Archivos de Texto", "*.txt"), ("Todos los archivos", "*.*")]
#     )

#     if not filepath: # Si el usuario cancela la selección
#         status_label.config(text="Selección de archivo cancelada.")
#         return

#     # Mostrar que el archivo está siendo procesado
#     status_label.config(text=f"Procesando: {os.path.basename(filepath)}...")
#     root.update_idletasks() # Actualiza la GUI inmediatamente

#     try:
#         with open(filepath, 'r', encoding='utf-8') as f:
#             contenido = f.read()

#         # Parámetros del QR y componentes (se mantienen fijos para este ejemplo)
#         contenido_modificado = adaptar_qr_y_reacomodar_componentes(
#             contenido,
#             nueva_pos=(300, 430),
#             nuevo_tam_qr=(2, 11),
#             espacio_extra=50,
#             nueva_pos_cuadro=(370, 925),
#             nueva_pos_letra=(370, 930)
#         )

#         # Pedir al usuario dónde guardar el archivo modificado
#         initial_dir = os.path.dirname(filepath) # Sugerir la misma carpeta del archivo original
#         initial_filename = f"Optimized_{os.path.basename(filepath)}" # Sugerir un nombre nuevo

#         save_path = filedialog.asksaveasfilename(
#             title="Guardar archivo optimizado como...",
#             defaultextension=".txt",
#             initialdir=initial_dir,
#             initialfile=initial_filename,
#             filetypes=[("Archivos de Texto", "*.txt"), ("Todos los archivos", "*.*")]
#         )

#         if not save_path: # Si el usuario cancela el guardado
#             status_label.config(text="Guardado de archivo cancelado.")
#             return

#         with open(save_path, 'w', encoding='utf-8') as f:
#             f.write(contenido_modificado)

#         messagebox.showinfo(
#             "Proceso Completado",
#             f"¡Archivo '{os.path.basename(filepath)}' optimizado y guardado exitosamente en:\n{save_path}"
#         )
#         status_label.config(text="Esperando...")

#     except Exception as e:
#         messagebox.showerror("Error de Procesamiento", f"Ocurrió un error al procesar el archivo: {e}")
#         status_label.config(text="Error.")


# # --- Configuración de la Ventana Principal ---
# root = tk.Tk()
# root.title("Optimizador de Archivos ZPL Individuales")
# root.geometry("450x200") # Tamaño inicial de la ventana, más compacto
# root.resizable(False, False) # Deshabilita el redimensionamiento
# root.config(bg="#f0f0f0") # Un color de fondo suave

# # --- Frame principal para organizar los widgets ---
# main_frame = tk.Frame(root, padx=20, pady=20, bg="#f0f0f0")
# main_frame.pack(expand=True, fill="both")

# # --- Descripción para el usuario ---
# info_label = tk.Label(main_frame, text="Haz clic para seleccionar un archivo ZPL (.txt) y optimizarlo.",
#                       font=("Arial", 10), bg="#f0f0f0", wraplength=400)
# info_label.pack(pady=(0, 20))

# # --- Botón para Seleccionar y Procesar ---
# btn_select_process = tk.Button(main_frame, text="Seleccionar y Optimizar Archivo",
#                                command=seleccionar_y_procesar_archivo,
#                                font=("Arial", 11, "bold"), bg="#007bff", fg="white",
#                                activebackground="#0056b3", padx=15, pady=8)
# btn_select_process.pack(pady=10)

# # --- Etiqueta de Estado ---
# status_label = tk.Label(main_frame, text="Esperando...", font=("Arial", 9, "italic"), bg="#f0f0f0", fg="#555555")
# status_label.pack(pady=(10, 0))

# # --- Iniciar el bucle de eventos de Tkinter ---
# root.mainloop()

# ______________Dezplasar partes de la etiqueta______________________
# import tkinter as tk
# from tkinter import filedialog, messagebox
# import os
# import re

# def desplazar_abajo_etiquetas(txt, desplazamiento_y=450):
#     """
#     Desplaza hacia abajo el contenido de las etiquetas ZPL agregando desplazamiento_y a todas las coordenadas Y en ^FOx,y.
#     """
#     def desplazar_coordenadas(match):
#         x = int(match.group(1))
#         y = int(match.group(2))
#         y_nuevo = y + desplazamiento_y
#         return f'^FO{x},{y_nuevo}'

#     # Reemplaza todas las ocurrencias ^FOx,y sumando desplazamiento solo al valor Y
#     txt_modificado = re.sub(r'\^FO(\d+),(\d+)', desplazar_coordenadas, txt)
#     return txt_modificado

# def seleccionar_y_procesar_archivo():
#     """
#     Permite al usuario seleccionar un archivo, lo procesa desplazando las etiquetas hacia abajo,
#     y luego pide dónde guardarlo.
#     """
#     filepath = filedialog.askopenfilename(
#         title="Selecciona el archivo ZPL para desplazar",
#         filetypes=[("Archivos de Texto", "*.txt"), ("Todos los archivos", "*.*")]
#     )

#     if not filepath:  # Si el usuario cancela la selección
#         status_label.config(text="Selección de archivo cancelada.")
#         return

#     status_label.config(text=f"Procesando: {os.path.basename(filepath)}...")
#     root.update_idletasks()

#     try:
#         with open(filepath, 'r', encoding='utf-8') as f:
#             contenido = f.read()

#         # Desplazar hacia abajo 3 cm ≈ 120 unidades ZPL (ajusta esta cantidad según necesidad)
#         contenido_modificado = desplazar_abajo_etiquetas(contenido, desplazamiento_y=450)

#         initial_dir = os.path.dirname(filepath)
#         initial_filename = f"Desplazado_{os.path.basename(filepath)}"

#         save_path = filedialog.asksaveasfilename(
#             title="Guardar archivo desplazado como...",
#             defaultextension=".txt",
#             initialdir=initial_dir,
#             initialfile=initial_filename,
#             filetypes=[("Archivos de Texto", "*.txt"), ("Todos los archivos", "*.*")]
#         )

#         if not save_path:
#             status_label.config(text="Guardado de archivo cancelado.")
#             return

#         with open(save_path, 'w', encoding='utf-8') as f:
#             f.write(contenido_modificado)

#         messagebox.showinfo(
#             "Proceso Completado",
#             f"¡Archivo '{os.path.basename(filepath)}' desplazado y guardado exitosamente en:\n{save_path}"
#         )
#         status_label.config(text="Esperando...")

#     except Exception as e:
#         messagebox.showerror("Error de Procesamiento", f"Ocurrió un error al procesar el archivo: {e}")
#         status_label.config(text="Error.")

# # --- Configuración de la Ventana Principal ---
# root = tk.Tk()
# root.title("Desplazador de Etiquetas ZPL")
# root.geometry("450x200")
# root.resizable(False, False)
# root.config(bg="#f0f0f0")

# main_frame = tk.Frame(root, padx=20, pady=20, bg="#f0f0f0")
# main_frame.pack(expand=True, fill="both")

# info_label = tk.Label(main_frame, text="Selecciona un archivo ZPL (.txt) para desplazar su contenido hacia abajo.",
#                       font=("Arial", 10), bg="#f0f0f0", wraplength=400)
# info_label.pack(pady=(0, 20))

# btn_select_process = tk.Button(main_frame, text="Seleccionar y Desplazar Archivo",
#                                command=seleccionar_y_procesar_archivo,
#                                font=("Arial", 11, "bold"), bg="#007bff", fg="white",
#                                activebackground="#0056b3", padx=15, pady=8)
# btn_select_process.pack(pady=10)

# status_label = tk.Label(main_frame, text="Esperando...", font=("Arial", 9, "italic"), bg="#f0f0f0", fg="#555555")
# status_label.pack(pady=(10, 0))

# root.mainloop()

# ______________Convertir a pdf una etiqueta______________________
# import tkinter as tk
# from tkinter import filedialog, messagebox
# import os
# import requests

# def zpl_to_pdf_bytes(zpl_code):
#     url = "http://api.labelary.com/v1/printers/8dpmm/labels/4x8/"
#     headers = {
#         "Accept": "application/pdf",
#         "Content-Type": "application/x-www-form-urlencoded"
#     }
#     response = requests.post(url, data=zpl_code.encode('utf-8'), headers=headers)
#     if response.status_code == 200:
#         return response.content
#     else:
#         raise Exception(f"Error al convertir ZPL a PDF: {response.status_code} - {response.text}")

# def seleccionar_y_procesar_archivo():
#     filepath = filedialog.askopenfilename(
#         title="Selecciona el archivo ZPL para convertir a PDF",
#         filetypes=[("Archivos de Texto", "*.txt")]
#     )
#     if not filepath:
#         status_label.config(text="Selección de archivo cancelada.")
#         return

#     status_label.config(text=f"Convirtiendo {os.path.basename(filepath)} a PDF...")
#     root.update_idletasks()

#     try:
#         with open(filepath, 'r', encoding='utf-8') as f:
#             contenido_zpl = f.read()

#         pdf_bytes = zpl_to_pdf_bytes(contenido_zpl)

#         initial_dir = os.path.dirname(filepath)
#         initial_filename = os.path.splitext(os.path.basename(filepath))[0] + ".pdf"

#         save_path = filedialog.asksaveasfilename(
#             title="Guardar archivo PDF como...",
#             defaultextension=".pdf",
#             initialdir=initial_dir,
#             initialfile=initial_filename,
#             filetypes=[("Archivos PDF", "*.pdf")]
#         )
#         if not save_path:
#             status_label.config(text="Guardado de archivo cancelado.")
#             return

#         with open(save_path, 'wb') as f:
#             f.write(pdf_bytes)

#         messagebox.showinfo(
#             "Proceso Completado",
#             f"Archivo PDF generado y guardado exitosamente en:\n{save_path}"
#         )
#         status_label.config(text="Esperando...")

#     except Exception as e:
#         messagebox.showerror("Error de Conversión", f"Ocurrió un error al convertir el archivo: {e}")
#         status_label.config(text="Error.")

# # Configuración de la Ventana Principal

# root = tk.Tk()
# root.title("Convertidor ZPL a PDF")
# root.geometry("450x200")
# root.resizable(False, False)
# root.config(bg="#f0f0f0")

# main_frame = tk.Frame(root, padx=20, pady=20, bg="#f0f0f0")
# main_frame.pack(expand=True, fill="both")

# info_label = tk.Label(main_frame, text="Selecciona un archivo ZPL (.txt) para convertirlo a PDF.",
#                       font=("Arial", 10), bg="#f0f0f0", wraplength=400)
# info_label.pack(pady=(0, 20))

# btn_select_process = tk.Button(main_frame, text="Seleccionar y Convertir a PDF",
#                                command=seleccionar_y_procesar_archivo,
#                                font=("Arial", 11, "bold"), bg="#007bff", fg="white",
#                                activebackground="#0056b3", padx=15, pady=8)
# btn_select_process.pack(pady=10)

# status_label = tk.Label(main_frame, text="Esperando...", font=("Arial", 9, "italic"),
#                         bg="#f0f0f0", fg="#555555")
# status_label.pack(pady=(10, 0))

# root.mainloop()
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import json

BASE_DIR = Path(__file__).parent
PLANTILLA = BASE_DIR / "label_3x6.zpl"

# -----------------------------
# MOTOR ZPL (SEGURO)
# -----------------------------
def generar_zpl(datos: dict) -> str:
    zpl = PLANTILLA.read_text(encoding="utf-8")

    for k, v in datos.items():
        zpl = zpl.replace(f"{{{{{k}}}}}", str(v))

    return zpl


# -----------------------------
# UI ACTION
# -----------------------------
def generar_archivo():
    try:
        save_path = filedialog.asksaveasfilename(
            title="Guardar etiqueta ZPL",
            defaultextension=".zpl",
            filetypes=[("ZPL", "*.zpl")]
        )
        if not save_path:
            return

        datos = {
            "LOGO": LOGO_GFA,
            "ORDER_ID": order_var.get(),
            "SHIPMENT": envio_var.get(),
            "MENSAJE": mensaje_var.get(),
            "BARCODE": barcode_var.get(),
            "BARCODE_IZQ": barcode_var.get()[:6],
            "BARCODE_DER": barcode_var.get()[6:],
            "RUTA": ruta_var.get(),
            "ORIGEN": origen_var.get(),
            "DESTINO": destino_var.get()
        }

        zpl_final = generar_zpl(datos)

        Path(save_path).write_text(zpl_final, encoding="utf-8")
        messagebox.showinfo("✅ Listo", "Etiqueta 3x6 generada correctamente")

    except Exception as e:
        messagebox.showerror("❌ Error", str(e))


# -----------------------------
# UI
# -----------------------------
root = tk.Tk()
root.title("🖨️ Generador ZPL 3x6")
root.geometry("600x420")
root.resizable(False, False)

def campo(label, var, row):
    tk.Label(root, text=label, anchor="w").grid(row=row, column=0, padx=10, pady=6, sticky="w")
    tk.Entry(root, textvariable=var, width=40).grid(row=row, column=1, padx=10)

order_var   = tk.StringVar(value="540596384")
envio_var   = tk.StringVar(value="60570665/1")
mensaje_var = tk.StringVar(value="ENTREGAR A COLECTA FULL")
barcode_var = tk.StringVar(value="46396839611")
ruta_var    = tk.StringVar(value="FCD06")
origen_var  = tk.StringVar(value="MX06")
destino_var = tk.StringVar(value="MXCD06")

campo("Order ID", order_var, 0)
campo("Envío", envio_var, 1)
campo("Mensaje", mensaje_var, 2)
campo("Código de barras", barcode_var, 3)
campo("Ruta", ruta_var, 4)
campo("Origen", origen_var, 5)
campo("Destino", destino_var, 6)

tk.Button(
    root,
    text="🚀 Generar ZPL 3x6",
    command=generar_archivo,
    bg="#0d6efd",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=20,
    pady=10
).grid(row=7, column=0, columnspan=2, pady=20)

root.mainloop()
