from pynput import keyboard

def ao_pressionar(tecla):
    # Exibe o valor recebido quando o callback for chamado.
    print(f"Pressionada: {tecla}")

def ao_soltar(tecla):
    # Exibe no terminal a tecla que foi solta.
    print(f"Solta: {tecla}")

    # Verifica se a tecla solta foi ESC.
    if tecla == keyboard.Key.esc:
        print("Encerrando a demonstração.")
        return False

with keyboard.Listener(
    on_press=ao_pressionar,
    on_release=ao_soltar,
) as listener:
    print("Listener ativo. Pressione e solte algumas teclas de teste.")
    print("Pressione ESC para encerrar.")
    listener.join()