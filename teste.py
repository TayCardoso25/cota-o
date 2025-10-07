from moneyAdvicer import pegarcotacoes

def test_pegarcotacoes_valida():
    """Teste prático verificando retorno da API para USD."""
    cotacao = pegarcotacoes("USD")
    assert cotacao is not None
    assert cotacao > 0
    print(f"Teste bem-sucedido! Cotação atual: R$ {cotacao}")
