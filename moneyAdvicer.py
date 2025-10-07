import requests

def pegarcotacoes(cod_moeda):
    """
    Função para consultar a cotação de uma moeda em relação ao Real (BRL).
    Parâmetro:
        cod_moeda (str): Código da moeda (ex: USD, EUR, GBP)
    Retorno:
        float: valor da cotação em BRL ou None em caso de erro.
    """
    try:
        requisicao = requests.get(f"https://economia.awesomeapi.com.br/json/last/{cod_moeda}-BRL")
        requisicao.raise_for_status()
        dados = requisicao.json()
        cotacao = float(dados[f'{cod_moeda}BRL']['bid'])
        return cotacao
    except Exception as e:
        print(f"Erro ao obter cotação: {e}")
        return None
