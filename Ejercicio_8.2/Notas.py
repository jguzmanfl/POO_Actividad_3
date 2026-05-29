import math
import tkinter as tk
from tkinter import messagebox

class Notas:
    def __init__(self):
        # Inicializa una lista fija de 5 elementos con valor 0.0
        self.listaNotas = [0.0] * 5

    def calcularPromedio(self):
        # Calcula el promedio de las notas
        suma = 0.0
        for i in range(0, len(self.listaNotas)):
            suma += self.listaNotas[i]
        return suma / len(self.listaNotas)

    def calcularDesviacion(self):
        # Calcula la desviación estándar utilizando el promedio
        prom = self.calcularPromedio()
        suma = 0.0
        for i in range(len(self.listaNotas)):
            suma += (self.listaNotas[i] - prom) ** 2
        return math.sqrt(suma / len(self.listaNotas))

    def calcularMenor(self):
        # Busca y retorna la nota con el valor más bajo
        menor = self.listaNotas[0]
        for i in range(len(self.listaNotas)):
            if self.listaNotas[i] < menor:
                menor = self.listaNotas[i]
        return menor

    def calcularMayor(self):
        # Busca y retorna la nota con el valor más alto
        mayor = self.listaNotas[0]
        for i in range(len(self.listaNotas)):
            if self.listaNotas[i] > mayor:
                mayor = self.listaNotas[i]
        return mayor

class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.inicio()
        self.title("Notas")  # Título de la ventana
        
        # Define el tamaño y centra la ventana en la pantalla
        ancho, alto = 280, 380
        sec_ancho = self.winfo_screenwidth()
        sec_alto = self.winfo_screenheight()
        x = (sec_ancho // 2) - (ancho // 2)
        y = (sec_alto // 2) - (alto // 2)
        self.geometry(f"{ancho}x{alto}+{x}+{y}")
        
        self.resizable(False, False)  # Evita que se cambie el tamaño

    def inicio(self):
        # Etiquetas y campos de texto para las 5 notas
        self.nota1 = tk.Label(self, text="Nota 1:")
        self.nota1.place(x=20, y=20, width=135, height=23)
        self.campoNota1 = tk.Entry(self)
        self.campoNota1.place(x=105, y=20, width=135, height=23)

        self.nota2 = tk.Label(self, text="Nota 2:")
        self.nota2.place(x=20, y=50, width=135, height=23)
        self.campoNota2 = tk.Entry(self)
        self.campoNota2.place(x=105, y=50, width=135, height=23)

        self.nota3 = tk.Label(self, text="Nota 3:")
        self.nota3.place(x=20, y=80, width=135, height=23)
        self.campoNota3 = tk.Entry(self)
        self.campoNota3.place(x=105, y=80, width=135, height=23)

        self.nota4 = tk.Label(self, text="Nota 4:")
        self.nota4.place(x=20, y=110, width=135, height=23)
        self.campoNota4 = tk.Entry(self)
        self.campoNota4.place(x=105, y=110, width=135, height=23)

        self.nota5 = tk.Label(self, text="Nota 5:")
        self.nota5.place(x=20, y=140, width=135, height=23)
        self.campoNota5 = tk.Entry(self)
        self.campoNota5.place(x=105, y=140, width=135, height=23)

        # Botón Calcular
        self.calcular = tk.Button(self, text="Calcular", command=lambda: self.actionPerformed("calcular"))
        self.calcular.place(x=20, y=170, width=100, height=23)

        # Botón Limpiar
        self.limpiar = tk.Button(self, text="Limpiar", command=lambda: self.actionPerformed("limpiar"))
        self.limpiar.place(x=125, y=170, width=80, height=23)

        # Etiquetas para mostrar los resultados
        self.promedio = tk.Label(self, text="Promedio = ", anchor="w")
        self.promedio.place(x=20, y=210, width=135, height=23)

        self.desviacion = tk.Label(self, text="Desviación = ", anchor="w")
        self.desviacion.place(x=20, y=240, width=200, height=23)

        self.mayor = tk.Label(self, text="Nota mayor = ", anchor="w")
        self.mayor.place(x=20, y=270, width=120, height=23)

        self.menor = tk.Label(self, text="Nota menor = ", anchor="w")
        self.menor.place(x=20, y=300, width=120, height=23)

    def actionPerformed(self, accion):
        # Gestiona los eventos de los botones
        if accion == "calcular":
            try:
                notas = Notas()
                
                # Obtiene y convierte los valores de los campos de texto
                notas.listaNotas[0] = float(self.campoNota1.get())
                notas.listaNotas[1] = float(self.campoNota2.get())
                notas.listaNotas[2] = float(self.campoNota3.get())
                notas.listaNotas[3] = float(self.campoNota4.get())
                notas.listaNotas[4] = float(self.campoNota5.get())

                # Calcula y formatea los resultados en las etiquetas
                self.promedio.config(text=f"Promedio = {notas.calcularPromedio():.2f}")
                
                desv = notas.calcularDesviacion()
                self.desviacion.config(text=f"Desviación estándar = {desv:.2f}")
                
                self.mayor.config(text=f"Valor mayor = {notas.calcularMayor()}")
                self.menor.config(text=f"Valor menor = {notas.calcularMenor()}")
                
            except ValueError:
                messagebox.showerror("Error", "Por favor, ingresa valores numéricos válidos en todas las notas.")

        elif accion == "limpiar":
            # Borra el contenido de todos los campos de texto
            self.campoNota1.delete(0, tk.END)
            self.campoNota2.delete(0, tk.END)
            self.campoNota3.delete(0, tk.END)
            self.campoNota4.delete(0, tk.END)
            self.campoNota5.delete(0, tk.END)


class Principal:
    @staticmethod
    def main():
        # Crea la ventana principal
        miVentanaPrincipal = VentanaPrincipal()
        # Muestra la ventana e inicia la aplicación (equivalente a setVisible)
        miVentanaPrincipal.mainloop()

if __name__ == "__main__":
    Principal.main()
