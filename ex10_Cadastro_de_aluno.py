import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
janela=tk.Tk()

#funcoes
def confirmar():
    nome_aluno = nome.get()
    turma_aluno = turma.get()
    turno_aluno = turno.get()
    interesses_aluno = []
    if jogos.get():
            interesses_aluno.append("Jogos")
    if esportes.get():
            interesses_aluno.append("Esportes")
    if artes.get():
            interesses_aluno.append("Artes")
    if not interesses_aluno:
        interesses_aluno.append("Nenhum interesse selecionado")
    
    messagebox.showinfo("Cadastro Realizado", f"Aluno: {nome_aluno}\nTurma: {turma_aluno}\nTurno: {turno_aluno}\nInteresses: {(interesses_aluno)}")
    
def validar():
    nome_aluno = nome.get()
    turma_aluno = turma.get()
    turno_aluno = turno.get()
    termos_aluno = termos.get()
    if not nome_aluno or not turma_aluno or not turno_aluno or not termos_aluno:
        messagebox.showwarning("Aviso", "Preencha todos os campos obrigatórios.")
    else:
        return confirmar()
   

def limpar():
    if messagebox.askyesno("Limpar", "Tem certeza que deseja limpar os campos?"):
        jogos.set(False)
        esportes.set(False)
        artes.set(False)
        nome.delete(0, tk.END)
        turma.set("")

        
def sair():
    if messagebox.askyesno("Sair", "Tem certeza que deseja sair?"):
        janela.destroy()

#janela
janela.title("Cadastro de aluno")
janela.geometry("500x400")
janela.resizable(False, False)


#variaveis
jogos = tk.BooleanVar()
esportes = tk.BooleanVar()
artes = tk.BooleanVar()

turno=tk.StringVar()

termos = tk.BooleanVar()


#texto
tk.Label(janela, text="Nome do Aluno: ").grid(row=0, column=0, padx=10, pady=10)
nome = tk.Entry(janela)
nome.grid(row=0, column=1)

# combobox
tk.Label(janela, text="Turma: ").grid(row=1, column=0, padx=10, pady=10)
turma = ttk.Combobox(janela, values=["1MI", "1MA", "1ML"])
turma.grid(row=1, column=1, padx=10, pady=10)

#botoes
tk.Label(janela, text="Turno: ").grid(row=2, column=0, padx=10, pady=10)    
tk.Radiobutton(janela, text="Manha", value="Manha", variable=turno).grid(row=3, column=0, padx=10, pady=10)
tk.Radiobutton(janela, text="Tarde", value="Tarde", variable=turno).grid(row=3, column=1, padx=10, pady=10)
tk.Radiobutton(janela, text="Noite", value="Noite", variable=turno).grid(row=3, column=2, padx=10, pady=10)


tk.Label(janela, text="Interesses: ").grid(row=4, column=0, padx=10, pady=10)
tk.Checkbutton(janela, text="Jogos", variable=jogos).grid(row=5, column=0, padx=10, pady=10)
tk.Checkbutton(janela, text="Esportes", variable=esportes).grid(row=5, column=1, padx=10, pady=10)
tk.Checkbutton(janela, text="Artes", variable=artes).grid(row=5, column=2, padx=10, pady=10)

tk.Checkbutton(janela, text="Li e concordo com os termos", variable=termos).grid(row=6, column=0, padx=10, pady=10)

tk.Button(janela, text="Cadastrar", command=validar).grid(row=7, column=0, padx=10, pady=10)
tk.Button(janela, text="Limpar", command=limpar).grid(row=7, column=1, padx=10, pady=10)
tk.Button(janela, text="Sair", command=sair).grid(row=7, column=2, padx=10, pady=10)

janela.mainloop()