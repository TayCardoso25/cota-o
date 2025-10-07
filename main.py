import PySimpleGUI as psg
from moneyAdvicer import pegarcotacoes
from utils import salvar_historico, validar_codigo

psg.theme("DarkBlue3")

layout = [
    [psg.Text("Digite o código da moeda (ex: USD, EUR, GBP):")],
    [psg.InputText(key="nomeCotacao")],
    [psg.Button("Pegar Cotação"), psg.Button("Ver Histórico"), psg.Button("Sair")],
    [psg.Text("", key="texto_cotacao", size=(40, 2))],
]

janela = psg.Window("Sistema de Cotação de Moedas", layout)

while True:
    evento, valores = janela.read()
    if evento in (psg.WIN_CLOSED, "Sair"):
        break

    if evento == "Pegar Cotação":
        cod_cotacao = valores["nomeCotacao"].upper().strip()
        if not validar_codigo(cod_cotacao):
            janela["texto_cotacao"].update("❌ Código inválido! Exemplo: USD")
            continue

        cotacao = pegarcotacoes(cod_cotacao)
        if cotacao:
            janela["texto_cotacao"].update(f"💰 Cotação do {cod_cotacao}: R$ {cotacao:.2f}")
            salvar_historico(cod_cotacao, cotacao)
        else:
            janela["texto_cotacao"].update("⚠️ Não foi possível obter a cotação.")

    elif evento == "Ver Histórico":
        try:
            with open("historico.txt", "r", encoding="utf-8") as arq:
                conteudo = arq.read()
            psg.popup_scrolled(conteudo or "Sem histórico disponível.", title="Histórico de Cotações")
        except FileNotFoundError:
            psg.popup("Nenhum histórico encontrado.")
            
janela.close()
