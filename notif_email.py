from notificador import Notificador
from usuario import Usuario
from typing import List, Optional
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

class NotificadorEmail(Notificador):
    def __init__(self, smtp_server: str = None, smtp_port: int = None, email_remetente: str = None, senha: str = None):
        self.smtp_server = smtp_server or os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = smtp_port or os.getenv("SMTP_PORT", "587")
        self.email_remetente = email_remetente or os.getenv("EMAIL_REMETENTE", "")
        self.senha = senha or os.getenv("EMAIL_SENHA", "")
        
    def obter_tipo(self):
        return "Email"

    def enviar(self, mensagem: str, destinatarios: Optional[List[Usuario]] = None):

        if not destinatarios:
            print(f"[EMAIL] Simulação: {mensagem}")
        
        if not self.email_remetente or not self.senha:
            print(f"[EMAIL] Configuração nao encontrada..")
            print(f"[EMAIL] Configure no arquivo .env")
            for usuario in destinatarios:
                print(f"-> Email Simulado para {usuario.contato}: {mensagem}")
            return
        
        try:
            servidor = smtplib.SMTP(self.smtp_server, self.smtp_port)
            servidor.starttls()
            servidor.login(self.email_remetente, self.senha)

            for usuario in destinatarios:
                msg = MIMEMultipart()
                msg["From"] = self.email_remetente
                msg["To"] = usuario.contato
                msg["Subject"] = "Notificação do Sistema POO"
                msg.attach(MIMEText(mensagem, 'plain', "utf-8"))

                servidor.send_message(msg)
                print(f"[EMAIL] Enviado para {usuario.contato}")

            servidor.quit()

        except Exception as e:
            print(f"[EMAIL] Erro ao Enviar") 
            print(f"[EMAIL] Simulando envio para {len(destinatarios)} destinatario(s)")
            for usuario in destinatarios:
                print(f" Email simulado para {usuario.contato}: {mensagem}")
