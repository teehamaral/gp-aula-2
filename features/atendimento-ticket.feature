# language: pt

Funcionalidade: Atendimento do Ticket
  Cenario: Visualização e atendimento de tickets
    Dado que o agente está autenticado
    Quando acessa o painel de atendimentos
    Então deve visualizar todos os tickets pendentes em fila
    E deve conseguir acessar um ticket

