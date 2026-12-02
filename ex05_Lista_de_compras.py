import tkinter as tk
from tkinter import messagebox


#Funções

def total_da_lista():
    total.config(text=f"Total de itens: {lista.size()}")
    
def adicionar():
    item = ad_item.get()
    if item:
        lista.insert(tk.END, item)
    else:
        messagebox.showwarning("Aviso", "Preencha todos os campos.")

    total_da_lista()

def limpar():
    if messagebox.askyesno("Confirmar", "Deseja limpar a lista?"):
        lista.delete(0, tk.END)

        total_da_lista()

def remover():
    selecionar = lista.curselection()
    if selecionar:
        lista.delete(selecionar)
    else:
        messagebox.showwarning("Aviso", "Selecione um item para remover.")

    total_da_lista()


#Janela
janela = tk.Tk()

janela.title("Lista de compras")
janela.geometry("360x200")


#Lista
lista=tk.Listbox(janela)
lista.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

#botao
tk.Button(janela, text="Adicionar", command=adicionar).place(x=140, y=80)
ad_item = tk.Entry(janela)
ad_item.place(x=150, y=50)

tk.Button(janela, text="Limpar Lista", command=limpar).place(x=220, y=80)

tk.Button(janela, text="Remover Item", command=remover).place(x=170, y=110)

#txto
total=tk.Label(janela, text=f"Total de itens: 0")
total.place(x=150, y=140)


janela.mainloop()