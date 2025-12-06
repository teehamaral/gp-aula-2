from behave import given, when, then
from datetime import datetime


@given('que o agente está visualizando um ticket ativo')
def step_given_agente_visualizando_ticket_ativo(context):
    # Simulando um ticket ativo sendo visualizado pelo agente
    context.ticket = {
        "id": 123,
        "status": "aberto",
        "assunto": "Problema técnico",
        "data_abertura": datetime.now()
    }
    context.agente_visualizando = True
    context.ticket_visualizado = True


@when('ele clica em "Encerrar"')
def step_when_clica_encerrar(context):
    # Simulando o clique no botão "Encerrar"
    if getattr(context, 'ticket_visualizado', False):
        context.acoes_encerramento = {
            "clicou_encerrar": True,
            "horario_acao": datetime.now()
        }
        context.ticket["status"] = "encerrado"
        context.ticket["data_encerramento"] = context.acoes_encerramento["horario_acao"]
    else:
        context.acoes_encerramento = None


@then('o sistema deve marcar o ticket como encerrado incluindo o horário da ação')
def step_then_ticket_marcado_encerrado(context):
    # Verificando se o ticket foi marcado como encerrado com horário
    assert getattr(context, 'ticket_visualizado', False), "Ticket não estava sendo visualizado"
    assert getattr(context, 'acoes_encerramento', None) is not None, "Ação de encerramento não foi executada"
    assert context.acoes_encerramento["clicou_encerrar"] == True, "Botão Encerrar não foi clicado"
    assert context.ticket["status"] == "encerrado", "Ticket não foi marcado como encerrado"
    assert "data_encerramento" in context.ticket, "Horário de encerramento não foi registrado"
    assert context.ticket["data_encerramento"] is not None, "Horário de encerramento está vazio"

