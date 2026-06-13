# Sistema de Notificações Multiplataforma

Projeto desenvolvido em Python com foco em Programação Orientada a Objetos (POO) e aplicação dos princípios SOLID.

O sistema permite o envio de notificações por diferentes plataformas, utilizando uma arquitetura extensível e desacoplada que facilita a manutenção e a adição de novos canais de comunicação.

##  Funcionalidades

* Envio de notificações por Email (envio real).
* Simulação de envio por SMS.
* Simulação de envio por WhatsApp.
* Cadastro e gerenciamento de usuários.
* Persistência de dados utilizando SQLite.
* Registro de notificações em arquivo de log.
* Interface interativa via terminal.

##  Tecnologias Utilizadas

* Python 3
* SQLite
* python-dotenv
* SMTP (envio de e-mails)

##  Conceitos 

### Programação Orientada a Objetos (POO)

* Classes e Objetos
* Herança
* Polimorfismo
* Abstração
* Encapsulamento

### Princípios SOLID

* **SRP (Single Responsibility Principle)**: cada classe possui uma responsabilidade específica.
* **DIP (Dependency Inversion Principle)**: utilização de abstrações para reduzir acoplamento entre componentes.

## ⚙️ Como Executar

### Pré-requisitos

```bash
pip install -r requirements.txt
```

### Clone o repositório

```bash
git clone https://github.com/raphaelaztreis/NOTIFICADOR-EM-PYTHON__PROGRAMACAO-ORIENTADA-A-OBJETOS.git
cd NOTIFICADOR-EM-PYTHON__PROGRAMACAO-ORIENTADA-A-OBJETOS
```

### Configure o arquivo `.env`

```env
EMAIL_REMETENTE=seu_email@gmail.com
EMAIL_SENHA=sua_senha_de_app
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

### Execute o projeto

```bash
python main.py
```

##  Estrutura do Projeto

```text
.
├── main.py
├── menu.py
├── gerenciador.py
├── usuario.py
├── database.py
├── notificador.py
├── notif_email.py
├── notif_sms.py
├── notif_whatsapp.py
├── notif_log.py
├── requirements.txt
├── README.md
└── .gitignore
```

##  Autoria

O sistema de notificações multiplataforma foi desenvolvido como um projeto prático em sala de aula, por Raphaela Reis, sob orientação do Professor Tiago Castro. O projeto explora conceitos de Programação Orientada a Objetos (POO), incluindo padrões como Dependency Inversion Principle, Single Responsibility Principle e o uso de interfaces (ABC).
