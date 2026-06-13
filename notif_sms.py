from notificador import Notificador
from usuario import Usuario
from typing import List, Optional

class NotificadorSMS(Notificador):

    def obter_tipo(self):
        return 'Sms'

    def enviar(self, mensagem: str, destinatarios: Optional[List[Usuario]] = None):
        
        if not destinatarios:
            print(f"[SMS] Simulação: {mensagem}")
            return
        
        print(f"[SMS] Simulado - Envio para {len(destinatarios)} destinatario(s)")
        for usuario in destinatarios:
            print(f"-> SMS simulado para {usuario.contato}: {mensagem}")
        
