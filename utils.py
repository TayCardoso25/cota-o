import datetime

def salvar_historico(moeda, valor):
    """Salva o histórico de consultas em arquivo texto."""
    with open("historico.txt", "a", encoding="utf-8") as arquivo:
        data = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        arquivo.write(f"{data} - {moeda}: R$ {valor}\n")

def validar_codigo(cod):
    """Verifica se o código de moeda possui 3 letras."""
    return cod.isalpha() and len(cod) == 3
