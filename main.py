# =========================================================
# PROYECTO: GESTIÓN DE TAREAS CON INTERFAZ GRÁFICA (GUI)
# ESTUDIANTE: Rosario Chamba
# CARRERA: Ingeniería en Tecnologías de la Información
# SEMANA: 16 --- Manejo de Eventos y Atajos de Teclado
# =========================================================


import tkinter as tk
from tkinter import messagebox


class GestorTareasTI:
    def __init__(self, root):
        self.root = root
        self.root.title("Control de Deberes - Rosario Chamba")
        self.root.geometry("480x620")
        self.root.configure(bg="#1e272e")

        # Protocolo de cierre
        self.root.protocol("WM_DELETE_WINDOW", self.salir_confirmado)

        # --- INTERFAZ ---
        tk.Label(root, text=" Mis Deberes de TI", font=("Century Gothic", 20, "bold"),
                 bg="#1e272e", fg="#0fbcf9").pack(pady=20)

        # Entrada de texto
        self.entrada_tarea = tk.Entry(root, font=("Segoe UI", 12), width=30)
        self.entrada_tarea.pack(pady=10)
        self.entrada_tarea.focus_set()

        # Botón Añadir
        tk.Button(root, text="Añadir Materia / Deber", command=self.agregar_tarea,
                  bg="#05c46b", fg="white", font=("Segoe UI", 10, "bold"),
                  width=25, relief="flat", cursor="hand2").pack(pady=10)

        # Lista de tareas
        self.lista_tareas = tk.Listbox(root, font=("Segoe UI", 11), width=45, height=12,
                                       bg="#ffffff", fg="#2d3436", relief="flat",
                                       selectbackground="#3498db")
        self.lista_tareas.pack(pady=15, padx=20)

        # Botones de Acción (Aquí corregí el nombre del frame)
        self.frame_botones = tk.Frame(root, bg="#1e272e")
        self.frame_botones.pack(pady=10)

        tk.Button(self.frame_botones, text="Marcar Finalizada", command=self.marcar_completada,
                  bg="#3c40c6", fg="white", width=18).grid(row=0, column=0, padx=10)

        tk.Button(self.frame_botones, text="Eliminar", command=self.eliminar_tarea,
                  bg="#ff3f34", fg="white", width=18).grid(row=0, column=1, padx=10)

        # --- ATAJOS DE TECLADO (CORREGIDOS) ---
        self.root.bind('<Return>', lambda e: self.agregar_tarea())
        self.root.bind('<Control-c>', lambda e: self.marcar_completada())
        self.root.bind('<Control-C>', lambda e: self.marcar_completada())
        self.root.bind('<Control-d>', lambda e: self.eliminar_tarea())
        self.root.bind('<Control-D>', lambda e: self.eliminar_tarea())
        self.root.bind('<Escape>', lambda e: self.salir_confirmado())

        # Mensaje de bienvenida
        messagebox.showinfo("Bienvenida", "Hola Rosario. Ingresa tus materias para llevar el control.")

    def agregar_tarea(self):
        """Añade la materia que tú escribas."""
        texto = self.entrada_tarea.get().strip()
        if texto:
            self.lista_tareas.insert(tk.END, f" PENDIENTE: {texto}")
            self.entrada_tarea.delete(0, tk.END)
        else:
            messagebox.showwarning("Atención", "Escribe el nombre de la materia primero.")

    def marcar_completada(self):
        """Marca como resuelta y muestra cuántas faltan."""
        try:
            indice = self.lista_tareas.curselection()[0]
            tarea = self.lista_tareas.get(indice)

            if "✔" not in tarea:
                # Cambiar estado visual
                nueva = tarea.replace("PENDIENTE:", "RESUELTA")
                self.lista_tareas.delete(indice)
                self.lista_tareas.insert(indice, f"{nueva} ✔")
                self.lista_tareas.itemconfig(indice, fg="#009432")

                # --- LÓGICA DE REPORTE (Lo que me pediste) ---
                todas = self.lista_tareas.get(0, tk.END)
                faltantes = [t for t in todas if "PENDIENTE:" in t]
                num_faltan = len(faltantes)

                if num_faltan > 0:
                    messagebox.showinfo("Reporte de Avance",
                                        f"¡Materia finalizada!\n\nRosario, aún te faltan {num_faltan} tareas por resolver.")
                else:
                    messagebox.showinfo("¡Felicidades!", "¡Ya no tienes tareas pendientes por hoy!")

        except IndexError:
            # Solo muestra error si no se está escribiendo para no interrumpir
            if self.root.focus_get() != self.entrada_tarea:
                messagebox.showwarning("Selección", "Primero selecciona una tarea de la lista.")

    def eliminar_tarea(self):
        try:
            indice = self.lista_tareas.curselection()[0]
            self.lista_tareas.delete(indice)
        except IndexError:
            if self.root.focus_get() != self.entrada_tarea:
                messagebox.showwarning("Selección", "Selecciona qué tarea deseas eliminar.")

    def salir_confirmado(self):
        if messagebox.askyesno("Salir", "¿Estás segura de cerrar el gestor de deberes?"):
            messagebox.showinfo("Despedida", "¡Éxitos en tus estudios de TI, Rosario!")
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = GestorTareasTI(root)
    root.mainloop()
   