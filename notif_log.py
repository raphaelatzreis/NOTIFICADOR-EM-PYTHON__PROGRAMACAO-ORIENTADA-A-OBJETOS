from notificador import Notificador
from datetime import datetime
from typing import List, Optional
from usuario import Usuario


class NotificadorLog(Notificador):

    def obter_tipo(self) -> str:
        return "Log"

    def enviar(self, mensagem: str, destinatarios: Optional[List[Usuario]] = None):

        timestamp = self._generate_timestamp()

        if destinatarios:
            destinatarios_info = ", ".join([f"{u.contato} ({u.plataforma})" for u in destinatarios])
            log_message = f"{timestamp} - [LOG] {mensagem} | Destinatarios: {destinatarios_info}"
        else:
            log_message = f"{timestamp} - [LOG] {mensagem}"

        with open("log.txt", "a") as file: 
            file.write(log_message) 
    
    def _generate_timestamp(self):
        """Gera timestamp formatado para o log"""
        return datetime.now().strftime("%d/%m/%Y-%H:%M:%S")