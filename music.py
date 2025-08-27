from tkinter import *
import tkinter as tk
import pygame


def musica():
    pygame.mixer.init()

    pygame.mixer.music.load('JUMP.mp3')

    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        continue

    pygame.quit()

janela = tk.Tk()
janela.title("Reprodutor de Música")


botao_selecionar = tk.Button(janela, text="Selecionar Música", command=musica)
botao_selecionar.pack(pady=10)

# Botão para tocar a música (inicialmente desabilitado)
botao_tocar = tk.Button(janela, text="Tocar Música", command=musica, state="disabled")
botao_tocar.pack(pady=10)
janela.mainloop()

