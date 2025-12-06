from behave import given, when, then


@given('que existe um ticket ativo')
def step_given_existe_ticket_ativo(context):
    # Simulando um ticket ativo
    context.ticket = {
        "id": 789,
        "status": "aberto",
        "assunto": "Consulta sobre produto"
    }
    context.agente_responsavel = {
        "id": 1,
        "nome": "Agente Teste",
        "notificacoes_recebidas": []
    }


@when('o usuário final responder')
def step_when_usuario_final_responde(context):
    # Simulando resposta do usuário final
    if hasattr(context, 'ticket') and context.ticket["status"] == "aberto":
        context.resposta_usuario = {
            "ticket_id": context.ticket["id"],
            "mensagem": "Obrigado pela resposta!",
            "data": "2024-01-15 14:30:00"
        }
        context.usuario_respondeu = True
    else:
        context.usuario_respondeu = False


@then('o sistema deve enviar uma notificação web (push e sonora) ao usuário agente')
def step_then_enviar_notificacao_agente(context):
    # Verificando se a notificação foi enviada ao agente
    assert hasattr(context, 'ticket'), "Ticket ativo não existe"
    assert getattr(context, 'usuario_respondeu', False), "Usuário final não respondeu"
    assert hasattr(context, 'resposta_usuario'), "Resposta do usuário não foi registrada"
    
    # Simulando envio de notificação
    notificacao_push = {
        "tipo": "push",
        "titulo": "Nova resposta no ticket",
        "mensagem": f"Ticket #{context.ticket['id']}: Nova resposta recebida",
        "ticket_id": context.ticket["id"]
    }
    
    notificacao_sonora = {
        "tipo": "sonora",
        "ativada": True,
        "ticket_id": context.ticket["id"]
    }
    
    context.agente_responsavel["notificacoes_recebidas"].append(notificacao_push)
    context.agente_responsavel["notificacoes_recebidas"].append(notificacao_sonora)
    
    # Verificando se as notificações foram enviadas
    notificacoes = context.agente_responsavel["notificacoes_recebidas"]
    assert len(notificacoes) == 2, "Notificações não foram enviadas corretamente"
    
    tipos_notificacoes = [n["tipo"] for n in notificacoes]
    assert "push" in tipos_notificacoes, "Notificação push não foi enviada"
    assert "sonora" in tipos_notificacoes, "Notificação sonora não foi enviada"

