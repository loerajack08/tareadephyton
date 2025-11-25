import tkinter as tk
from tkinter import ttk
import string
import random

class PasswordGeneratorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Generador de Contraseñas Seguras")
        self.root.geometry("500x350")
        self.root.resizable(False, False)

        self.crear_estilo()
        self.crear_widgets()

    # ----------------------- ESTILOS VISUALES -------------------------
    def crear_estilo(self):
        style = ttk.Style()
        style.configure("TLabel", font=("Segoe UI", 11))
        style.configure("TEntry", font=("Segoe UI", 11))
        style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=5)
        style.configure("Success.TLabel", foreground="green")
        style.configure("Error.TLabel", foreground="red")

    # ----------------------- WIDGETS PRINCIPALES ----------------------
    def crear_widgets(self):

        # --- Campo: longitud de contraseña ---
        ttk.Label(self.root, text="Longitud de la contraseña:").grid(
            row=0, column=0, padx=20, pady=15, sticky="w"
        )
        self.entry_longitud = ttk.Entry(self.root, width=10)
        self.entry_longitud.grid(row=0, column=1, padx=10, pady=15)

        # --- Combobox: Nivel de seguridad ---
        ttk.Label(self.root, text="Nivel de seguridad:").grid(
            row=1, column=0, padx=20, pady=15, sticky="w"
        )

        self.combo_seguridad = ttk.Combobox(
            self.root,
            values=["Básica", "Intermedia", "Alta"],
            state="readonly",
            width=15
        )
        self.combo_seguridad.grid(row=1, column=1, padx=10, pady=15)
        self.combo_seguridad.current(0)

        # --- Checkbox: incluir símbolos ---
        self.incluir_simbolos = tk.BooleanVar()
        self.check_simbolos = ttk.Checkbutton(
            self.root,
            text="¿Incluir símbolos especiales?",
            variable=self.incluir_simbolos
        )
        self.check_simbolos.grid(row=2, column=0, columnspan=2, padx=20, pady=10, sticky="w")

        # --- Botón generar ---
        self.btn_generar = ttk.Button(
            self.root,
            text="Generar Contraseña",
            command=self.generar_contrasena
        )
        self.btn_generar.grid(row=3, column=0, columnspan=2, pady=20)

        # --- Campo resultado ---
        ttk.Label(self.root, text="Contraseña generada:").grid(
            row=4, column=0, padx=20, pady=10, sticky="w"
        )

        self.entry_resultado = ttk.Entry(self.root, width=40)
        self.entry_resultado.grid(row=4, column=1, padx=10, pady=10)

        # --- Etiqueta de estado ---
        self.lbl_estado = ttk.Label(self.root, text="")
        self.lbl_estado.grid(row=5, column=0, columnspan=2, pady=15)

    # ----------------------- VALIDACIONES ----------------------------
    def validar(self):
        try:
            longitud = int(self.entry_longitud.get())
            if longitud < 6 or longitud > 32:
                self.actualizar_estado("La longitud debe ser entre 6 y 32.", error=True)
                return None
            return longitud
        except ValueError:
            self.actualizar_estado("Ingresa un número válido.", error=True)
            return None

    # ----------------------- GENERAR CONTRASEÑA -----------------------
    def generar_contrasena(self):
        longitud = self.validar()
        if longitud is None:
            return

        # Definir caracteres según nivel
        nivel = self.combo_seguridad.get()
        caracteres = string.ascii_letters

        if nivel == "Intermedia":
            caracteres += string.digits
        elif nivel == "Alta":
            caracteres += string.digits + string.ascii_uppercase

        if self.incluir_simbolos.get():
            caracteres += "!@#$%^&*()-_=+{}[]:;,.?"

        # Generar contraseña
        contrasena = "".join(random.choice(caracteres) for _ in range(longitud))

        self.entry_resultado.delete(0, tk.END)
        self.entry_resultado.insert(0, contrasena)

        self.actualizar_estado("Contraseña generada con éxito.", error=False)

    # ----------------------- ETIQUETA ESTADO --------------------------
    def actualizar_estado(self, mensaje, error=False):
        if error:
            self.lbl_estado.config(text=mensaje, style="Error.TLabel")
        else:
            self.lbl_estado.config(text=mensaje, style="Success.TLabel")


# ------------------------ EJECUCIÓN --------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorGUI(root)
    root.mainloop()
