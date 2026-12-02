import tkinter as tk
from tkinter import messagebox

#Funções
def validar():
    usuario = login.get()
    senha_digitada = senha.get()

    if usuario == "aluno" and senha_digitada == "1234":
        messagebox.showinfo("Sucesso", f"Bem vindo(a), {usuario}!")
    elif usuario == "" or senha_digitada == "":
        messagebox.showwarning("Aviso", "Preencha todos os campos.")
    else:
        messagebox.showerror("Erro", "Usuário ou senha incorretos.")

def limpar():
    login.delete(0, tk.END)
    senha.delete(0, tk.END)

#Janela
janela = tk.Tk()
janela.title("Tela de Login")
janela.geometry("360x200")
janela.resizable(False, False)

#texto
tk.Label(janela, text="Login: ").grid(row=0, column=0, padx=10, pady=10)
login = tk.Entry(janela)
login.grid(row=0, column=1)

tk.Label(janela, text="Senha: ").grid(row=1, column=0, padx=10, pady=10)
senha = tk.Entry(janela, show="*")
senha.grid(row=1, column=1)

#botões
tk.Button(janela, text="Entrar", command=validar).grid(row=2, column=0, columnspan=2, pady=10)
tk.Button(janela, text="Limpar", command=limpar).grid(row=2, column=3, columnspan=2, pady=10)

janela.mainloop()