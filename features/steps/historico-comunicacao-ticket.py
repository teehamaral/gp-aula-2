from behave import given, when, then
from datetime import datetime, timedelta


@given('que existe um ticket ativo para este usuario')
def step_given_ticket_ativo_para_usuario(context):
    # Simulando um ticket ativo vinculado a um usuário específico, com histórico de comunicação
    context.usuario = {
        "id": 202,
        "nome": "Maria Usuária"
    }
    context.ticket = {
        "id": 456,
        "status": "aberto",
        "usuario_id": context.usuario["id"],
        "historico": []
    }
    base_time = datetime.now() - timedelta(hours=2)
    context.ticket["historico"].extend([
        {
            "tipo": "mensagem",
            "conteudo": "Olá, preciso de ajuda.",
            "autor": "usuario",
            "data": base_time
        },
        {
            "tipo": "mensagem",
            "conteudo": "Olá Maria! Como posso ajudar?",
            "autor": "agente",
            "data": base_time + timedelta(minutes=15)
        },
        {
            "tipo": "anexo",
            "conteudo": "imagem.png",
            "autor": "usuario",
            "data": base_time + timedelta(minutes=18)
        },
        {
            "tipo": "atualizacao",
            "conteudo": "Ticket atribuído ao agente João",
            "autor": "sistema",
            "data": base_time + timedelta(minutes=21)
        }
    ])


@when('o histórico é acessado por um agente')
def step_when_historico_acessado_por_agente(context):
    # Simulando acesso ao histórico por um agente
    if hasattr(context, 'ticket') and context.ticket["status"] == "aberto":
        context.historico_acessado = True
        # Ordenando o histórico por data (cronológica)
        context.historico_exibido = sorted(
            context.ticket["historico"],
            key=lambda x: x["data"]
        )
    else:
        context.historico_acessado = False
        context.historico_exibido = []


@then('o sistema deve exibir todas as mensagens, anexos e atualizações em ordem cronológica')
def step_then_exibir_historico_cronologico(context):
    # Verificando se o histórico é exibido em ordem cronológica
    assert hasattr(context, 'ticket'), "Ticket ativo não existe"
    assert getattr(context, 'historico_acessado', False), "Histórico não foi acessado"
    assert hasattr(context, 'historico_exibido'), "Histórico não foi carregado"
    assert len(context.historico_exibido) > 0, "Histórico está vazio"
    
    # Verificando se está em ordem cronológica
    datas = [item["data"] for item in context.historico_exibido]
    assert datas == sorted(datas), "Histórico não está em ordem cronológica"
    
    # Verificando se contém mensagens, anexos e atualizações
    tipos_encontrados = set(item["tipo"] for item in context.historico_exibido)
    assert "mensagem" in tipos_encontrados, "Mensagens não foram exibidas"
    assert "anexo" in tipos_encontrados, "Anexos não foram exibidos"
    assert "atualizacao" in tipos_encontrados, "Atualizações não foram exibidas"

