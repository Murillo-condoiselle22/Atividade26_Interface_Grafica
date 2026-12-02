import tkinter as tk
from tkinter import messagebox
janela=tk.Tk()

#Funçoes
def contar_palavras():
    texto = area.get("1.0", tk.END)
    palavras = len(texto.split())
    if palavras == 0:
        messagebox.showinfo("Contagem de Palavras", "Não há nada escrito.")
    else:
        messagebox.showinfo("Contagem de Palavras", f"Número de palavras: {palavras}")


def limpar():
    if messagebox.askyesno("Limpar", "Tem certeza que deseja limpar o texto?"):
        area.delete("1.0", tk.END)

def sair():
    if messagebox.askyesno("Sair", "Tem certeza que deseja sair?"):
        janela.destroy()

def maiusculas():
    texto = area.get("1.0", "end-1c")
    if texto.strip() == "":
        messagebox.showinfo("Aviso","Não há nada escrito.")
    else:
        area.delete("1.0", tk.END)
    area.insert(tk.END, texto.upper())

#janela
janela.title("Bloco de notas")
janela.geometry("400x300")

#area de texto
area = tk.Text(janela, height=12, width=50)
area.pack(padx=10, pady=10)

#botoes
cont=tk.Button(janela, text="Contar palavras", command=contar_palavras).pack(side=tk.LEFT, padx=10, pady=10)
maius=tk.Button(janela, text="Maiúsculas", command=maiusculas).pack(side=tk.RIGHT, padx=10, pady=10)
limp=tk.Button(janela, text="Limpar", command=limpar).pack(side=tk.RIGHT, padx=10, pady=10)
sair=tk.Button(janela, text="Sair", command=sair).pack(side=tk.RIGHT, padx=10, pady=10)

janela.mainloop()