import tkinter as tk
from tkinter import messagebox

def calcular_temps():
   if(tbCelcius.get() or tbFarenheit.get() or tbKelvin.get()):
        try:
            print ("Calculando temperaturas...")
            if  (tbCelcius.get()):
                print ("Calculando Celcius...")
                ce=float(tbCelcius.get())
                fa= (ce*9/5)+32
                tbFarenheit.delete(0, tk.END)
                tbFarenheit.insert(0, str(round(fa, 2)))
                ke= ce + 273.15
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(ke, 2)))
            elif (tbFarenheit.get()):
                print ("Calculando Farenheit...")
                fa=float(tbFarenheit.get())
                ce= (fa-32)*5/9
                tbCelcius.delete(0, tk.END)
                tbCelcius.insert(0, str(round(ce, 2)))
                ke= ce + 273.15
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(ke, 2)))
            elif (tbKelvin.get()):
                print ("Calculando Kelvin...")
                ke=float(tbKelvin.get())
                ce= ke - 273.15
                fa= (ce*9/5)+32
                tbCelcius.delete(0, tk.END)
                tbCelcius.insert(0, str(round(ce, 2)))
                tbFarenheit.delete(0, tk.END)
                tbFarenheit.insert(0, str(round(fa, 2)))
        except ValueError:
            messagebox.showerror("Error!!", "Ingresa un valor valido para el Calculo.")
   else:
        messagebox.showerror("Error!!", "Ingresa un valor valido para el Calculo.")

def limpiar():
    messagebox.showinfo("Limpiando...", "Espera un momento mientras se termina de limpiar....")
    tbCelcius.delete(0, tk.END)
    tbFarenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)

ventana = tk.Tk()                                                                              
ventana.title("Conversor basico de temperatura")

#Etiquetas
#tk.Label(ventana, text="Celsius:").grid(row=0, column=0, padx=10, pady=10)
lbCelcius = tk.Label(ventana, text="Celsius:")
lbCelcius.grid(row=1, column=0, padx=10, pady=10)
lbFarenheit = tk.Label(ventana, text="Farenheit:")
lbFarenheit.grid(row=2, column=0, padx=10, pady=10)
lbKelvin = tk.Label(ventana, text="Kelvin:")
lbKelvin.grid(row=3, column=0, padx=10, pady=10)

#Entradas
tbCelcius = tk.Entry(ventana)
tbFarenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbCelcius.grid(row=1, column=1, padx=10, pady=10)
tbFarenheit.grid(row=2, column=1, padx=10, pady=10)
tbKelvin.grid(row=3, column=1, padx=10, pady=10)

#Botones
btn_calcular = tk.Button(ventana, text="Calcular", command = calcular_temps)
btn_limpiar = tk.Button(ventana, text="Limpiar",command =  limpiar)

btn_calcular.grid(row=4, column=0, padx=10, pady=10)
btn_limpiar.grid(row=4, column=1, padx=10, pady=10)

#Ejecucion de la ventana
ventana.mainloop()