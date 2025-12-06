# language: pt

Funcionalidade: Histórico e Comunicação do Ticket
  Cenario: Visualização do histórico do ticket
    Dado que existe um ticket ativo para este usuario
    Quando o histórico é acessado por um agente
    Então o sistema deve exibir todas as mensagens, anexos e atualizações em ordem cronológica
