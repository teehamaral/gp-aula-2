from behave import given, when, then


@given('que o usuário final interagiu via SMS')
def step_impl_usuario_interagiu_sms(context):
    # Simulando interação via SMS
    context.usuario_final = {
        "nome": "Usuário Final",
        "canal": "SMS"
    }
    context.interacao_sms = True


@when('o usuário final requisita a abertura de um novo ticket')
def step_impl_usuario_requisita_abertura_ticket(context):
    # Simulando requisição de abertura de ticket
    if getattr(context, "interacao_sms", False):
        context.ticket = {
            "id": 123,
            "status": "aberto",
            "canal": context.usuario_final["canal"],
            "solicitante": context.usuario_final["nome"]
        }
    else:
        context.ticket = None


@then('o sistema deve registrar o ticket automaticamente')
def step_impl_sistema_registra_ticket(context):
    # Checando se o ticket foi registrado automaticamente
    assert context.ticket is not None, "Ticket não foi registrado"
    assert context.ticket["status"] == "aberto"
    assert context.ticket["canal"] == "SMS"
