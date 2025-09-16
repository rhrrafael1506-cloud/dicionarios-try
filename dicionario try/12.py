try:
    resultado = 10 / 0  # simula falha
except Exception as e:
    print("Erro:", e)
finally:
    print("Processo de relatório finalizado, com ou sem erros.")