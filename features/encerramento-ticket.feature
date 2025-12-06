# language: pt

Funcionalidade: Encerramento do Ticket
  Cenario: Encerramento do ticket ativo
    Dado que o agente está visualizando um ticket ativo
    Quando ele clica em "Encerrar"
    Então o sistema deve marcar o ticket como encerrado incluindo o horário da ação
