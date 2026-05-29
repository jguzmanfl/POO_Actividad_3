import math
import tkinter as tk
from tkinter import messagebox

class FiguraGeometrica:
    def __init__(self):
        # Atributos privados para el volumen y la superficie
        self._volumen = 0.0
        self._superficie = 0.0

    @property
    def volumen(self):
        # Método getter para obtener el volumen
        return self._volumen

    @volumen.setter
    def volumen(self, volumen):
        # Método setter para establecer el volumen
        self._volumen = volumen

    @property
    def superficie(self):
        # Método getter para obtener la superficie
        return self._superficie

    @superficie.setter
    def superficie(self, superficie):
        # Método setter para establecer la superficie
        self._superficie = superficie


class Cilindro(FiguraGeometrica):
    def __init__(self, radio, altura):
        super().__init__()
        self._radio = radio
        self._altura = altura
        # Calcula y establece el volumen y la superficie mediante las propiedades heredadas
        self.volumen = self.calcularVolumen()
        self.superficie = self.calcularSuperficie()

    def calcularVolumen(self):
        # Calcula el volumen del cilindro
        volumen = math.pi * self._altura * (self._radio ** 2.0)
        return volumen

    def calcularSuperficie(self):
        # Calcula la superficie total del cilindro
        areaLadoA = 2.0 * math.pi * self._radio * self._altura
        areaLadoB = 2.0 * math.pi * (self._radio ** 2.0)
        return areaLadoA + areaLadoB


class Esfera(FiguraGeometrica):
    def __init__(self, radio):
        super().__init__()
        self._radio = radio
        # Calcula y establece el volumen y la superficie mediante las propiedades heredadas
        self.volumen = self.calcularVolumen()
        self.superficie = self.calcularSuperficie()

    def calcularVolumen(self):
        # Calcula el volumen de la esfera
        volumen = 1.333 * math.pi * (self._radio ** 3.0)
        return volumen

    def calcularSuperficie(self):
        # Calcula la superficie de la esfera
        superficie = 4.0 * math.pi * (self._radio ** 2.0)
        return superficie

class Piramide(FiguraGeometrica):
    def __init__(self, base, altura, apotema):
        super().__init__()
        self._base = base
        self._altura = altura
        self._apotema = apotema
        # Calcula y establece el volumen y la superficie mediante las propiedades heredadas
        self.volumen = self.calcularVolumen()
        self.superficie = self.calcularSuperficie()

    def calcularVolumen(self):
        # Calcula el volumen de la pirámide
        volumen = ((self._base ** 2.0) * self._altura) / 3.0
        return volumen

    def calcularSuperficie(self):
        # Calcula la superficie total de la pirámide
        areaBase = self._base ** 2.0
        areaLado = 2.0 * self._base * self._apotema
        return areaBase + areaLado


class VentanaCilindro(tk.Toplevel):
    def __init__(self):
        super().__init__()
        self.inicio()
        self.title("Cilindro")  # Título de la ventana
        self.geometry("280x210")  # Tamaño de la ventana
        # Centrar la ventana respecto a la pantalla principal
        self.geometry("+%d+%d" % (self.winfo_screenwidth()/2 - 140, self.winfo_screenheight()/2 - 105))
        self.resizable(False, False)  # Bloquea el cambio de tamaño

    def inicio(self):
        # Etiqueta y campo de texto para el radio
        self.radio_label = tk.Label(self, text="Radio (cms):", anchor="w")
        self.radio_label.place(x=20, y=20, width=135, height=23)
        self.campoRadio = tk.Entry(self)
        self.campoRadio.place(x=100, y=20, width=135, height=23)

        # Etiqueta y campo de texto para la altura
        self.altura_label = tk.Label(self, text="Altura (cms):", anchor="w")
        self.altura_label.place(x=20, y=50, width=135, height=23)
        self.campoAltura = tk.Entry(self)
        self.campoAltura.place(x=100, y=50, width=135, height=23)

        # Botón para calcular
        self.calcular = tk.Button(self, text="Calcular", command=self.actionPerformed)
        self.calcular.place(x=100, y=80, width=135, height=23)

        # Etiquetas para mostrar los resultados
        self.volumen = tk.Label(self, text="Volumen (cm3):", anchor="w")
        self.volumen.place(x=20, y=110, width=220, height=23)

        self.superficie = tk.Label(self, text="Superficie (cm2):", anchor="w")
        self.superficie.place(x=20, y=140, width=220, height=23)

    def actionPerformed(self):
        error = False
        try:
            # Obtiene y convierte el radio y la altura ingresados
            radio_val = float(self.campoRadio.get())
            altura_val = float(self.campoAltura.get())
            
            # Crea el objeto Cilindro (asumiendo que ya está en tu archivo)
            cilindro = Cilindro(radio_val, altura_val)
            
            # Muestra los resultados formateados
            self.volumen.config(text=f"Volumen (cm3): {cilindro.calcularVolumen():.2f}")
            self.superficie.config(text=f"Superficie (cm2): {cilindro.calcularSuperficie():.2f}")
            
        except Exception:
            error = True
            
        finally:
            if error:
                # Muestra un cuadro de diálogo si ocurre algún error de formato o campo vacío
                messagebox.showerror("Error", "Campo nulo o error en formato de número")



class VentanaEsfera(tk.Toplevel):
    def __init__(self):
        super().__init__()
        self.inicio()
        self.title("Esfera")  # Establece el título de la ventana
        self.geometry("280x200")  # Establece el tamaño de la ventana
        # Posiciona la ventana en el centro de la pantalla
        self.geometry("+%d+%d" % (self.winfo_screenwidth()/2 - 140, self.winfo_screenheight()/2 - 100))
        self.resizable(False, False)  # Evita que se cambie el tamaño

    def inicio(self):
        # Establece la etiqueta y campo de texto para el radio
        self.radio = tk.Label(self, text="Radio (cms):", anchor="w")
        self.radio.place(x=20, y=20, width=135, height=23)
        self.campoRadio = tk.Entry(self)
        self.campoRadio.place(x=100, y=20, width=135, height=23)

        # Establece el botón para realizar los cálculos
        self.calcular = tk.Button(self, text="Calcular", command=self.actionPerformed)
        self.calcular.place(x=100, y=50, width=135, height=23)

        # Establece las etiquetas para mostrar los resultados
        self.volumen = tk.Label(self, text="Volumen (cm3):", anchor="w")
        self.volumen.place(x=20, y=90, width=220, height=23)

        self.superficie = tk.Label(self, text="Superficie (cm2):", anchor="w")
        self.superficie.place(x=20, y=120, width=220, height=23)

    def actionPerformed(self):
        error = False
        try:
            # Obtiene y convierte el valor numérico del radio
            radio_val = float(self.campoRadio.get())
            
            # Se crea un objeto Esfera
            esfera = Esfera(radio_val)
            
            # Se muestran los resultados formateados
            self.volumen.config(text=f"Volumen (cm3): {esfera.calcularVolumen():.2f}")
            self.superficie.config(text=f"Superficie (cm2): {esfera.calcularSuperficie():.2f}")
            
        except Exception:
            error = True  # Si ocurre una excepción
            
        finally:
            if error:
                # Si ocurre una excepción, se muestra un mensaje de error
                messagebox.showerror("Error", "Campo nulo o error en formato de número")

class VentanaPiramide(tk.Toplevel):
    def __init__(self):
        super().__init__()
        self.inicio()
        self.title("Pirámide")  # Establece el título de la ventana
        self.geometry("280x240")  # Establece el tamaño de la ventana
        # Posiciona la ventana en el centro de la pantalla
        self.geometry("+%d+%d" % (self.winfo_screenwidth()/2 - 140, self.winfo_screenheight()/2 - 120))
        self.resizable(False, False)  # Evita que se cambie el tamaño

    def inicio(self):
        # Establece la etiqueta y campo de texto para la base
        self.base = tk.Label(self, text="Base (cms):", anchor="w")
        self.base.place(x=20, y=20, width=135, height=23)
        self.campoBase = tk.Entry(self)
        self.campoBase.place(x=120, y=20, width=135, height=23)

        # Establece la etiqueta y campo de texto para la altura
        self.altura = tk.Label(self, text="Altura (cms):", anchor="w")
        self.altura.place(x=20, y=50, width=135, height=23)
        self.campoAltura = tk.Entry(self)
        self.campoAltura.place(x=120, y=50, width=135, height=23)

        # Establece la etiqueta y campo de texto para el apotema
        self.apotema = tk.Label(self, text="Apotema (cms):", anchor="w")
        self.apotema.place(x=20, y=80, width=135, height=23)
        self.campoApotema = tk.Entry(self)
        self.campoApotema.place(x=120, y=80, width=135, height=23)

        # Establece el botón para realizar los cálculos
        self.calcular = tk.Button(self, text="Calcular", command=self.actionPerformed)
        self.calcular.place(x=120, y=110, width=135, height=23)

        # Establece las etiquetas para mostrar los resultados
        self.volumen = tk.Label(self, text="Volumen (cm3):", anchor="w")
        self.volumen.place(x=20, y=140, width=220, height=23)

        self.superficie = tk.Label(self, text="Superficie (cm2):", anchor="w")
        self.superficie.place(x=20, y=170, width=220, height=23)

    def actionPerformed(self):
        error = False
        try:
            # Obtiene y convierte los valores numéricos de los campos de texto
            base_val = float(self.campoBase.get())
            altura_val = float(self.campoAltura.get())
            apotema_val = float(self.campoApotema.get())
            
            # Se crea un objeto Piramide
            piramide = Piramide(base_val, altura_val, apotema_val)
            
            # Se muestran los resultados formateados
            self.volumen.config(text=f"Volumen (cm3): {piramide.calcularVolumen():.2f}")
            self.superficie.config(text=f"Superficie (cm2): {piramide.calcularSuperficie():.2f}")
            
        except Exception:
            error = True  # Si ocurre una excepción
            
        finally:
            if error:
                # Si ocurre una excepción, se muestra un mensaje de error
                messagebox.showerror("Error", "Campo nulo o error en formato de número")


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.inicio()
        self.title("Figuras")  # Establece el título de la ventana
        self.geometry("350x160")  # Establece el tamaño de la ventana
        # Posiciona la ventana en el centro de la pantalla
        self.geometry("+%d+%d" % (self.winfo_screenwidth()/2 - 175, self.winfo_screenheight()/2 - 80))
        
        # Al cerrar esta ventana principal, se destruye la app por completo
        self.protocol("WM_DELETE_WINDOW", self.quit)

    def inicio(self):
        # Establece el botón del cilindro
        self.cilindro = tk.Button(self, text="Cilindro", command=lambda: self.actionPerformed("cilindro"))
        self.cilindro.place(x=20, y=50, width=80, height=23)

        # Establece el botón de la esfera
        self.esfera = tk.Button(self, text="Esfera", command=lambda: self.actionPerformed("esfera"))
        self.esfera.place(x=125, y=50, width=80, height=23)

        # Establece el botón de la pirámide
        self.piramide = tk.Button(self, text="Pirámide", command=lambda: self.actionPerformed("piramide"))
        self.piramide.place(x=225, y=50, width=100, height=23)

    def actionPerformed(self, boton):
        # Gestiona la apertura de las ventanas secundarias según el botón pulsado
        if boton == "esfera":
            ventana_esfera = VentanaEsfera()
            ventana_esfera.grab_set()  # Opcional: hace la ventana modal
            
        elif boton == "cilindro":
            ventana_cilindro = VentanaCilindro()
            ventana_cilindro.grab_set()
            
        elif boton == "piramide":
            ventana_piramide = VentanaPiramide()
            ventana_piramide.grab_set()

class Principal:
    @staticmethod
    def main():
        # Crea la ventana principal
        miVentanaPrincipal = VentanaPrincipal()
        # Establece que la ventana no puede cambiar su tamaño
        miVentanaPrincipal.resizable(False, False)
        # Muestra la ventana e inicia el bucle de la aplicación
        miVentanaPrincipal.mainloop()

# Bloque que ejecuta
if __name__ == "__main__":
    Principal.main()
