from notif_email import NotificadorEmail
from notif_sms import NotificadorSMS
from notif_whatsapp import NotificadorWhatsapp
from gerenciador import GerenciadorDeNotificacoes
from notif_log import NotificadorLog

from database import RepositorioUsuarioSQLite
from usuario import ServicoUsuario
from menu import MenuInterativo
from dotenv import load_dotenv
import os


def main():

    load_dotenv()

    email_configurado = os.getenv("EMAIL_REMETENTE") and os.getenv("EMAIL_SENHA")

    if email_configurado:
        print("Email Configurado - Envio Real Ativo")
    else:
        print("Email não configurado - Envio em modo Simulação")
        print("Configure o EMAIL_REMETENTE e EMAIL_SENHA")
    
    repositorio = RepositorioUsuarioSQLite('notificacoes.db')

    servico_usuario = ServicoUsuario(repositorio)

    #exemplo de uso:
    email = NotificadorEmail()
    sms = NotificadorSMS()
    log = NotificadorLog()
    zap = NotificadorWhatsapp()

    gerenciador = GerenciadorDeNotificacoes([email, sms, log, zap])

    menu = MenuInterativo(gerenciador, servico_usuario)
    menu.exibir_menu_principal()

if __name__ == "__main__":
    main()

