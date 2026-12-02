import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()

def total_pedido():
    total = 0
    if hamburguer.get():
        total += 18

    if batata.get():
        total += 10

    if refrigerante.get():
        total += 6

    if suco.get():
        total += 7

    if total == 0:
        messagebox.showwarning("Aviso", "Nenhum item foi selecionado.")
    else:
        messagebox.showinfo("Total do Pedido", f"O total do pedido é: R$ {total:.2f}".replace(".", ","))

        resultado.config(text=f"Total do pedido: R$ {total:.2f}".replace(".", ","))

def novo_pedido():
        hamburguer.set(False)
        batata.set(False)
        refrigerante.set(False)
        suco.set(False)
    
        resultado.config(text=f"Total do pedido: R$ 0.00")

#Variaveis
hamburguer = tk.BooleanVar()
batata = tk.BooleanVar()
refrigerante = tk.BooleanVar()
suco = tk.BooleanVar()

#janela
janela.title("Pedido de Lanchonete")
janela.geometry("360x200")

#texto
tk.Label(janela, text="Selecione os itens:").pack()
resultado = tk.Label(janela, text="Total do pedido: R$ 0.00")
resultado.pack()

#Botoes
botao_hamb=tk.Checkbutton(janela, text="Hambúrguer- R$ 18,00", variable=hamburguer)
botao_hamb.pack()

botao_batata=tk.Checkbutton(janela, text="Batata Frita- R$ 10,00", variable=batata)
botao_batata.pack()

botao_refri=tk.Checkbutton(janela, text="Refrigerante- R$ 6,00", variable=refrigerante)
botao_refri.pack()

botao_suco=tk.Checkbutton(janela, text="Suco- R$ 7,00 ", variable=suco)
botao_suco.pack()

tk.Button(janela, text="Total do Pedido", command=total_pedido).pack()
tk.Button(janela, text="Novo Pedido", command=novo_pedido).pack()

janela.mainloop()