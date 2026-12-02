import tkinter as tk
janela = tk.Tk()

#funcoes
def mudar():
    janela.config(bg=cor.get())
    texto.config(bg=cor.get())
    texto.config(font=("Arial", tamanho.get()))
    informar.config(text=f"Cor selecionada: {cor.get()}  Tamanho do texto: {tamanho.get()}", font=("Arial", 10), bg=cor.get())

def resetar():
    cor.set("white")
    tamanho.set(12)
    mudar()

#janela
janela.title("Mudança do visual da janela")
janela.geometry("460x320")
janela.resizable(False, False)

#cores
cor = tk.StringVar()
tk.Radiobutton(janela, text="Azul claro",value="light blue", variable=cor, command=mudar).pack()
tk.Radiobutton(janela, text="Verde claro",value="light green", variable=cor, command=mudar).pack()
tk.Radiobutton(janela, text="Amarelo",value="yellow", variable=cor, command=mudar).pack()
tk.Radiobutton(janela, text="Rosa",value="pink", variable=cor, command=mudar).pack()

#tamanho texto
tamanho = tk.IntVar()
tk.Radiobutton(janela, text="Pequeno(12)",value=12, variable=tamanho, command=mudar).pack()
tk.Radiobutton(janela, text="Médio(16)",value=16, variable=tamanho, command=mudar).pack()
tk.Radiobutton(janela, text="Grande(22)",value=22, variable=tamanho, command=mudar).pack()

#texto
texto = tk.Label(janela, text=f"Esse é o meu texto", font=("Arial", 12))
texto.pack(pady=10)

informar=tk.Label(janela, text=f"Cor selecionada: {cor.get()}  Tamanho do texto: {tamanho.get()}", font=("Arial", 10))
informar.pack(pady=10)

tk.Button(janela, text="Resetar", command=resetar).pack(pady=10)

janela.mainloop()
