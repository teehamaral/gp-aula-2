# language: pt

Funcionalidade: Notificação ao Agente sobre Resposta no Ticket
  Cenario: Notificação web e sonora ao agente quando houver resposta do usuário final
    Dado que existe um ticket ativo
    Quando o usuário final responder
    Então o sistema deve enviar uma notificação web (push e sonora) ao usuário agente
