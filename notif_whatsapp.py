from notificador import Notificador
from usuario import Usuario
from typing import List, Optional

class NotificadorWhatsapp(Notificador):

    def obter_tipo(self):
        return 'Zap'

    def enviar(self, mensagem: str, destinatarios: Optional[List[Usuario]] = None):
        
        if not destinatarios:
            print(f"[Zap] Simulação: {mensagem}")
            return
        
        print(f"[Zap] Simulado - Envio para {len(destinatarios)} destinatario(s)")
        for usuario in destinatarios:
            print(f"-> Whatsapp simulado para {usuario.contato}: {mensagem}")
        
