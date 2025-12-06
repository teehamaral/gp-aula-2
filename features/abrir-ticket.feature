# language: pt

Funcionalidade: Abertura de ticket via Webchat ou SMS
  Cenario: Abertura do ticket
    Dado que o usuário final interagiu via SMS
    Quando o usuário final requisita a abertura de um novo ticket
    Então o sistema deve registrar o ticket automaticamente
