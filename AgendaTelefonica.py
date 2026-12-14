import tkinter as tk
from tkinter import ttk, messagebox
from contacto import Contacto


class AgendaTelefonica:

    def __init__(self, ventana):

        self.__ventana = ventana
        self.__ventana.title("Agenda Telefónica")
        self.__ventana.geometry("1000x650")
        self.__ventana.configure(bg="#eaf2f8")

        # VECTOR DE CONTACTOS
        self.__contactos = [None] * 100
        self.__cantidad = 0

        # MATRIZ DE RESUMEN
        self.__matriz = [
            [0, 0],
            [0, 0],
            [0, 0]
        ]

        self.__categorias = [
            "Familia",
            "Trabajo",
            "Otro"
        ]

        self.crear_interfaz()

    # CREAR INTERFAZ GRÁFICA
    def crear_interfaz(self):

        titulo = tk.Label(
            self.__ventana,
            text="AGENDA TELEFÓNICA",
            font=("Arial", 22, "bold"),
            bg="#eaf2f8",
            fg="#154360"
        )
        titulo.pack(pady=15)

        formulario = tk.LabelFrame(
            self.__ventana,
            text="Datos del contacto",
            font=("Arial", 12, "bold"),
            bg="#eaf2f8",
            padx=15,
            pady=10
        )
        formulario.pack(fill="x", padx=20)

        tk.Label(
            formulario, text="Nombre:",
            bg="#eaf2f8"
        ).grid(row=0, column=0)

        self.nombre = tk.Entry(formulario, width=30)
        self.nombre.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(
            formulario, text="Teléfono:",
            bg="#eaf2f8"
        ).grid(row=0, column=2)

        self.telefono = tk.Entry(formulario, width=25)
        self.telefono.grid(row=0, column=3, padx=10, pady=5)

        tk.Label(
            formulario, text="Correo:",
            bg="#eaf2f8"
        ).grid(row=1, column=0)

        self.correo = tk.Entry(formulario, width=30)
        self.correo.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(
            formulario, text="Edad:",
            bg="#eaf2f8"
        ).grid(row=1, column=2)

        self.edad = tk.Entry(formulario, width=25)
        self.edad.grid(row=1, column=3, padx=10, pady=5)

        tk.Label(
            formulario, text="Categoría:",
            bg="#eaf2f8"
        ).grid(row=2, column=0)

        self.categoria = ttk.Combobox(
            formulario,
            values=self.__categorias,
            state="readonly",
            width=27
        )
        self.categoria.grid(row=2, column=1, padx=10, pady=5)
        self.categoria.current(0)

        self.favorito = tk.BooleanVar(value=False)

        tk.Checkbutton(
            formulario,
            text="Contacto favorito",
            variable=self.favorito,
            bg="#eaf2f8"
        ).grid(row=2, column=2, columnspan=2)

        # BOTONES
        botones = tk.Frame(
            self.__ventana,
            bg="#eaf2f8"
        )
        botones.pack(pady=15)

        opciones = [
            ("Registrar", self.registrar),
            ("Visualizar", self.visualizar),
            ("Consultar", self.consultar),
            ("Reporte", self.reporte),
            ("Salir", self.salir)
        ]

        for texto, funcion in opciones:
            tk.Button(
                botones,
                text=texto,
                command=funcion,
                bg="#2874a6",
                fg="white",
                width=14
            ).pack(side="left", padx=5)

        # BÚSQUEDA
        busqueda = tk.Frame(
            self.__ventana,
            bg="#eaf2f8"
        )
        busqueda.pack(pady=5)

        tk.Label(
            busqueda,
            text="Buscar:",
            bg="#eaf2f8"
        ).pack(side="left")

        self.buscar = tk.Entry(busqueda, width=30)
        self.buscar.pack(side="left", padx=5)

        self.criterio = ttk.Combobox(
            busqueda,
            values=["Nombre", "Categoría", "Favoritos"],
            state="readonly",
            width=15
        )
        self.criterio.pack(side="left", padx=5)
        self.criterio.current(0)

        # TABLA
        columnas = (
            "Nombre", "Teléfono", "Correo",
            "Categoría", "Edad", "Favorito"
        )

        marco = tk.Frame(self.__ventana)
        marco.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.tabla = ttk.Treeview(
            marco,
            columns=columnas,
            show="headings"
        )

        for columna in columnas:
            self.tabla.heading(columna, text=columna)
            self.tabla.column(columna, width=130)

        scroll = ttk.Scrollbar(
            marco,
            orient="vertical",
            command=self.tabla.yview
        )

        self.tabla.configure(
            yscrollcommand=scroll.set
        )

        self.tabla.pack(
            side="left",
            fill="both",
            expand=True
        )
        scroll.pack(side="right", fill="y")

    # REGISTRAR
    def registrar(self):

        if self.__cantidad >= 100:
            messagebox.showerror(
                "Error", "La agenda está llena."
            )
            return

        nombre = self.nombre.get().strip()
        telefono = self.telefono.get().strip()
        correo = self.correo.get().strip()
        categoria = self.categoria.get()

        if not nombre:
            messagebox.showerror(
                "Error", "Ingrese un nombre."
            )
            return

        if not telefono.isascii() or not telefono.isdigit() \
                or len(telefono) != 10:
            messagebox.showerror(
                "Error",
                "El teléfono debe tener 10 dígitos."
            )
            return

        partes = correo.split("@")

        if (
            len(partes) != 2
            or not partes[0]
            or "." not in partes[1]
            or partes[1].startswith(".")
            or partes[1].endswith(".")
            or " " in correo
        ):
            messagebox.showerror(
                "Error", "Correo inválido."
            )
            return

        try:
            edad = int(self.edad.get())

            if edad < 0 or edad > 120:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error",
                "Ingrese una edad válida entre 0 y 120."
            )
            return

        # DATO DE CARÁCTER
        caracter_favorito = "S" if self.favorito.get() else "N"

        # CONVERSIÓN A DATO LÓGICO
        favorito = caracter_favorito == "S"

        contacto = Contacto(
            nombre, telefono, correo,
            categoria, edad, favorito
        )

        self.__contactos[self.__cantidad] = contacto
        self.__cantidad += 1

        messagebox.showinfo(
            "Registro exitoso",
            "Contacto registrado correctamente."
        )

        self.limpiar()
        self.visualizar()

    # VISUALIZAR
    def visualizar(self):

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for i in range(self.__cantidad):
            contacto = self.__contactos[i]

            self.tabla.insert(
                "", "end",
                values=contacto.obtener_datos()
            )

    # CONSULTAR
    def consultar(self):

        texto = self.buscar.get().strip().lower()
        criterio = self.criterio.get()

        if criterio != "Favoritos" and not texto:
            messagebox.showwarning(
                "Aviso",
                "Ingrese un criterio de búsqueda."
            )
            return

        if criterio == "Categoría" and texto not in (
            "familia", "trabajo", "otro"
        ):
            messagebox.showerror(
                "Error",
                "Ingrese familia, trabajo u otro."
            )
            return

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        encontrados = 0

        for i in range(self.__cantidad):
            contacto = self.__contactos[i]

            if criterio == "Nombre":
                coincide = (
                    texto in contacto.obtener_nombre().lower()
                )

            elif criterio == "Categoría":
                coincide = (
                    texto == contacto.obtener_categoria().lower()
                )

            else:
                coincide = contacto.es_favorito()

            if coincide:
                self.tabla.insert(
                    "", "end",
                    values=contacto.obtener_datos()
                )
                encontrados += 1

        if encontrados == 0:
            messagebox.showinfo(
                "Consulta",
                "No se encontraron contactos."
            )

    # REPORTE
    def reporte(self):

        for i in range(3):
            for j in range(2):
                self.__matriz[i][j] = 0

        suma_edades = 0

        for i in range(self.__cantidad):

            contacto = self.__contactos[i]

            fila = self.__categorias.index(
                contacto.obtener_categoria()
            )

            columna = (
                0 if contacto.es_favorito() else 1
            )

            self.__matriz[fila][columna] += 1
            suma_edades += contacto.obtener_edad()

        total_favoritos = 0

        reporte = "REPORTE DE CONTACTOS\n\n"

        for i in range(3):
            reporte += (
                f"{self.__categorias[i]}: "
                f"{self.__matriz[i][0]} favoritos, "
                f"{self.__matriz[i][1]} no favoritos\n"
            )

            total_favoritos += self.__matriz[i][0]

        reporte += (
            f"\nTotal de contactos: {self.__cantidad}"
            f"\nTotal de favoritos: {total_favoritos}"
        )

        if self.__cantidad > 0:

            promedio = float(
                suma_edades / self.__cantidad
            )

            porcentaje = float(
                total_favoritos / self.__cantidad * 100
            )

            reporte += (
                f"\nEdad promedio: {promedio:.2f}"
                f"\nPorcentaje favoritos: {porcentaje:.2f}%"
            )

        messagebox.showinfo(
            "Reporte de resumen",
            reporte
        )

    # LIMPIAR CAMPOS
    def limpiar(self):

        self.nombre.delete(0, tk.END)
        self.telefono.delete(0, tk.END)
        self.correo.delete(0, tk.END)
        self.edad.delete(0, tk.END)

        self.categoria.current(0)
        self.favorito.set(False)

    # SALIR
    def salir(self):

        respuesta = messagebox.askyesno(
            "Salir",
            "¿Desea cerrar la agenda telefónica?"
        )

        if respuesta:
            self.__ventana.destroy()


# PROGRAMA PRINCIPAL
if __name__ == "__main__":

    ventana = tk.Tk()
    aplicacion = AgendaTelefonica(ventana)
    ventana.mainloop()