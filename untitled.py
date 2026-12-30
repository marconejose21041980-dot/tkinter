


import tkinter as tk
janela =tk.Tk()

janela.title("oi")

janela.geometry("400x300")

janela.configure(bg="blue")

texto=tk.Label(
  janela,
  text=("meu primeiro app"),
  font=('Arial',22,"bold"),
  fg="white"
)

button=tk.Button(
  janela,
  text=("entrar"),
  font=("Arial",15),
  fg="black"
  
)

texto.pack()

button.pack()

janela.mainloop
