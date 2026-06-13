from dataclasses import dataclass
from typing import List
from database import RepositorioUsuario

@dataclass
class Usuario:

    id : int
    plataforma : str #Email, Sms, Zap
    contato : str #Telefone, Email


class ServicoUsuario:

    def __init__(self, repositorio: RepositorioUsuario):
        self.repositorio = repositorio
    
    def cadastrar(self, plataforma: str, contato: str) -> bool:

        
        if not plataforma or not contato:
            return False
        
        plataforma = plataforma.strip().capitalize()
        contato = contato.strip()

        
        plataformas_validas = ["Email", "Sms", "Zap"]
        if plataforma not in plataformas_validas:
            return False
        
        return self.repositorio.adicionar(plataforma, contato)

    def obter_por_plataforma(self, plataforma: str) -> List[Usuario]:
        
        plataforma_normalizada = plataforma.strip().capitalize()
        resultados = self.repositorio.buscar_por_plataforma(plataforma_normalizada)

        return [Usuario(id = row[0], plataforma = plataforma_normalizada, contato = row[1]) for row in resultados]
    
    def obter_todos(self) -> List[Usuario]:

        resultados = self.repositorio.buscar_todos()
        return [Usuario(id=row[0], plataforma=row[1], contato=row[2]) for row in resultados]
    
    