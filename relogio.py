from tkinter import *
from time import strftime

janela = Tk()
janela.title("Relogio digital simples")

rotulo_relogio = Label(
    janela,
    font=("Arial", 40, "bold"),
    background="black",
    foreground="white"
)

def atualizar_relogio():
    horario_atual = strftime("%H:%M:%S %p")
    rotulo_relogio.config(text=horario_atual)
    rotulo_relogio.after(1000, atualizar_relogio)

rotulo_relogio.pack(anchor="center")

atualizar_relogio()

janela.mainloop()