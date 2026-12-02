import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()

#variavel
numero = 0

#texto
texto= tk.Label(janela, text=numero,fg="Black",bg="White", font=("Arial", 40,'bold') )
texto.pack()

#Funções
def aumentar():
    global numero
    numero +=1
    texto.config(text=numero)

    if numero == 10:
        messagebox.showinfo("Mensagem", "Você chegou a 10!")
        texto.config(fg="Red")

def zerar():
    global numero
    numero = 0
    texto.config(text=numero)
    texto.config(fg="Black")


#Janela
janela.title("Botão")
janela.geometry("360x200")
janela.resizable(False, False)

#Botoes
tk.Button(janela, text="+1",command=aumentar).place(x=160,y=150)

tk.Button(janela, text="Zerar",command=zerar).place(x=200,y=150)


janela.mainloop()
