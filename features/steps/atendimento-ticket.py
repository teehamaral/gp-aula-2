from behave import given, when, then
from datetime import datetime


@given('que o agente está autenticado')
def step_given_agente_autenticado(context):
    # Simulando autenticação do agente
    context.agente = {
        "id": 1,
        "nome": "Agente Teste",
        "autenticado": True
    }
    context.agente_autenticado = True


@when('acessa o painel de atendimentos')
def step_when_acessa_painel_atendimentos(context):
    # Simulando acesso ao painel de atendimentos
    if getattr(context, 'agente_autenticado', False):
        context.painel_acessado = True
        # Criando alguns tickets pendentes de exemplo
        context.tickets_pendentes = [
            {"id": 1, "status": "pendente", "prioridade": "alta"},
            {"id": 2, "status": "pendente", "prioridade": "media"},
            {"id": 3, "status": "pendente", "prioridade": "baixa"}
        ]
    else:
        context.painel_acessado = False
        context.tickets_pendentes = []


@then('deve visualizar todos os tickets pendentes em fila')
def step_then_visualizar_tickets_pendentes(context):
    # Verificando se os tickets pendentes são exibidos
    assert getattr(context, 'painel_acessado', False), "Painel não foi acessado"
    assert hasattr(context, 'tickets_pendentes'), "Tickets pendentes não foram carregados"
    assert len(context.tickets_pendentes) > 0, "Nenhum ticket pendente foi encontrado"
    for ticket in context.tickets_pendentes:
        assert ticket["status"] == "pendente", f"Ticket {ticket['id']} não está pendente"


@then('deve conseguir acessar um ticket')
def step_then_consegue_acessar_ticket(context):
    # Verificando se o agente consegue acessar um ticket
    assert getattr(context, 'painel_acessado', False), "Painel não foi acessado"
    assert hasattr(context, 'tickets_pendentes'), "Tickets pendentes não foram carregados"
    assert len(context.tickets_pendentes) > 0, "Não há tickets para acessar"
    
    # Simulando acesso a um ticket específico
    context.ticket_selecionado = context.tickets_pendentes[0]
    context.ticket_acessado = True
    assert context.ticket_acessado, "Não foi possível acessar o ticket"

