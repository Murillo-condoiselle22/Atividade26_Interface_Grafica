import tkinter as tk
from tkinter import messagebox

#Variavel
celsius_entrada=0
farenheit=0
resultado=0

#Funcoes
def converter():
    try:
        celsius=float(celsius_entrada.get().replace(",", "."))
    except ValueError:
        messagebox.showerror("Erro", "Digite Apenas Números")
        return

    farenheit = celsius * 9/5 + 32

    resultado.config(text=f"Celsius: {celsius:.1f}°C  Fahrenheit: {farenheit:.1f}°F", fg="Black")

def limpar():
    celsius_entrada.delete(0, tk.END)
    resultado.config(text="", fg="Black")

#Janela
janela = tk.Tk()
janela.title("Conversor de Temperatura")
janela.geometry("360x200")
janela.resizable(False, False)

#TEXTO
tk.Label(janela, text="Celsius:").grid(row=0, column=0, padx=10, pady=10)
celsius_entrada = tk.Entry(janela)
celsius_entrada.grid(row=0, column=1)


#Resultado
resultado = tk.Label(janela, text="", fg="Black")
resultado.grid(row=1, column=0, columnspan=2, pady=10)

#Botoes
tk.Button(janela, text="Converter",command=converter).grid(row=2, column=4, padx=10, pady=10)
tk.Button(janela, text="Limpar",command=limpar).grid(row=2, column=8, padx=10, pady=10)

janela.mainloop()