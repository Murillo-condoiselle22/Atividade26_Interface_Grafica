import tkinter as tk
from tkinter import messagebox
janela=tk.Tk()

#Funcoes
def ler_numeros():
    try:
        numero1=float(num1.get().replace(",", "."))
        numero2=float(num2.get().replace(",", "."))
        return numero1, numero2
    except ValueError:
        messagebox.showerror("Erro", "Digite Apenas Números")
        return None, None

def somar():
    numero1, numero2 = ler_numeros()
    if numero1 is not None and numero2 is not None:
        resultado.config(text=f"Resultado: {numero1 + numero2:.2f}".replace(".", ","))

def subtrair():
    numero1, numero2 = ler_numeros()
    if numero1 is not None and numero2 is not None:
        resultado.config(text=f"Resultado: {numero1 - numero2:.2f}".replace(".", ","))

def multiplicar():  
    numero1, numero2 = ler_numeros()
    if numero1 is not None and numero2 is not None:
        resultado.config(text=f"Resultado: {numero1 * numero2:.2f}".replace(".", ","))

def dividir():
    numero1, numero2 = ler_numeros()
    if numero1 is not None and numero2 is not None:
        if numero2 == 0:
            messagebox.showwarning("Erro", "Divisão por zero não é possivel.")
        else:
            resultado.config(text=f"Resultado: {numero1 / numero2:.2f}".replace(".", ","))

#Janela
janela.title("Calculadora")
janela.geometry("360x200")

#Entrada
tk.Label(janela, text="Número 1:").grid(row=0, column=0, padx=10, pady=10)
num1=tk.Entry(janela)
num1.grid(row=0, column=1, padx=10, pady=10)

tk.Label(janela, text="Número 2:").grid(row=1, column=0, padx=10, pady=10)
num2=tk.Entry(janela)
num2.grid(row=1, column=1, padx=10, pady=10)

#frames
frame_botoes=tk.Frame(janela)
frame_botoes.place(x=150, y=110)

frame_resultado=tk.Frame(janela)
frame_resultado.place(x=150, y=140)

#texto e botoes

resultado=tk.Label(frame_resultado, text="Resultado: ")
resultado.pack()

mais=tk.Button(frame_botoes, text="+", command=somar)
menos=tk.Button(frame_botoes, text="-", command=subtrair)
vezes=tk.Button(frame_botoes, text="x", command=multiplicar)
dividir=tk.Button(frame_botoes, text="÷", command=dividir)

mais.pack(side="left")
menos.pack(side="left")
vezes.pack(side="left")
dividir.pack(side="left")

janela.mainloop()