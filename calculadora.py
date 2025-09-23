import tkinter as tk
from tkinter import messagebox

# Função para calcular resistores em série
def calcular_serie():
    try:
        # Pega os valores digitados no campo de entrada
        valores = entrada.get().split(",")
        # Converte os valores para float
        resistores = [float(v.strip()) for v in valores if v.strip() != ""]
        
        # Verifica se há resistores
        if not resistores:
            raise ValueError("Nenhum valor inserido.")
        
        # Cálculo série: soma de todos os resistores
        resultado = sum(resistores)
        
        # Mostra resultado formatado com 2 casas decimais
        resultado_label.config(text=f"Resultado (Série): {resultado:.2f} Ω")
    
    except ValueError:
        messagebox.showerror("Erro", "Digite apenas números separados por vírgula.")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

# Função para calcular resistores em paralelo
def calcular_paralelo():
    try:
        # Pega os valores digitados no campo de entrada
        valores = entrada.get().split(",")
        # Converte os valores para float
        resistores = [float(v.strip()) for v in valores if v.strip() != ""]
        
        # Verifica se há resistores
        if not resistores:
            raise ValueError("Nenhum valor inserido.")
        
        # Evita divisão por zero
        if 0 in resistores:
            raise ZeroDivisionError("Não é possível calcular com resistor de 0 Ω.")
        
        # Cálculo paralelo: 1 / (1/R1 + 1/R2 + ...)
        resultado = 1 / sum(1/r for r in resistores)
        
        # Mostra resultado formatado com 2 casas decimais
        resultado_label.config(text=f"Resultado (Paralelo): {resultado:.2f} Ω")
    
    except ValueError:
        messagebox.showerror("Erro", "Digite apenas números separados por vírgula.")
    except ZeroDivisionError as e:
        messagebox.showerror("Erro", str(e))
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

# ---------------- INTERFACE GRÁFICA ---------------- #

# Cria a janela principal
janela = tk.Tk()
janela.title("Calculadora de Resistores")
janela.geometry("400x200")  # Tamanho fixo da janela

# Rótulo explicativo
rotulo = tk.Label(janela, text="Digite os valores dos resistores separados por vírgula:")
rotulo.pack(pady=5)

# Campo de entrada
entrada = tk.Entry(janela, width=40)
entrada.pack(pady=5)

# Botões de cálculo
btn_serie = tk.Button(janela, text="Calcular Série", command=calcular_serie)
btn_serie.pack(pady=5)

btn_paralelo = tk.Button(janela, text="Calcular Paralelo", command=calcular_paralelo)
btn_paralelo.pack(pady=5)

# Área de resultado
resultado_label = tk.Label(janela, text="Resultado aparecerá aqui")
resultado_label.pack(pady=10)

# Executa a interface
janela.mainloop()
