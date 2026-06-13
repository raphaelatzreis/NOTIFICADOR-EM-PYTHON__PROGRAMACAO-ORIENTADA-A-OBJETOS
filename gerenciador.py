from notificador import Notificador
from usuario import Usuario
from typing import List, Optional


class GerenciadorDeNotificacoes:
    def __init__(self, notificadores: list[Notificador]):
        self.notificadores = notificadores

    def enviar_todos(self, mensagem: str, destinatarios: Optional[List[Usuario]] = None):
        for notificador in self.notificadores:
            notificador.enviar(mensagem, destinatarios)
    
    def enviar_por_plataforma(self, mensagem: str, plataforma: str, destinatarios: List[Usuario]):

        plataforma_normalizada = plataforma.capitalize()

        for notificador in self.notificadores:
            if notificador.obter_tipo() == plataforma_normalizada:
                notificador.enviar(mensagem, destinatarios)
                return

        print(f"Plataforma {plataforma} não encontrada.") 
    
    def obter_notificador_por_tipo(self, tipo:str) -> Optional[Notificador]:
        
        tipo_normalizado = tipo.capitalize()

        for notificador in self.notificadores:
            if notificador.obter_tipo() == tipo_normalizado:
                return notificador
        
        return None