import tkinter as tk
#Janela
janela = tk.Tk()
janela.title("Cartão de visitas")
janela.geometry("360x200")
janela.config(bg="black")
janela.resizable(False, False)


#texto
tk.Label(janela, text="MURILLO MOREIRA CARVALHO",fg="red",bg="black", font=("Arial", 16,'bold') ).place(x=10, y=25)
tk.Label(janela, text="Tecnico Informatica",fg="gray",bg="black", font=("Arial", 16) ).place(x=10, y=50)
tk.Label(janela, text="Etec Alberto Santos Dumont",fg="blue",bg="black", font=("Arial", 16) ).place(x=10, y=75)

#botao
tk.Button(janela, text="fechar",fg="black",command=janela.destroy).place(x=150, y=120)

janela.mainloop()
