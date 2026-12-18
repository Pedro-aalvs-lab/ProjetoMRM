from datetime import date, time
from sqlmodel import SQLModel, Field, Relationship

class Usuario(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user: str = Field(title="Nome de Usuário", unique=True)
    nome: str = Field(title="Nome do Usuário")
    senha: str = Field(title="Senha")
    tipo_conta: str = Field(default="aluno", title="Tipo da Conta")

class Sala_de_musica(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

class Instrumentos(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    tipo: str = Field(title="Tipo do instrumento")
    nome: str = Field(title="Nome do instrumento")
    sala_de_musica: Sala_de_musica = Relationship()
    sala_de_musica_id: int = Field(foreign_key="sala_de_musica.id")

class Reserva(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    data_emprestimo: date = Field(default_factory=date.today, title="data da reserva")
    horario_inicio: time = Field(title="ínicio do emprestimo")
    horario_fim: time = Field(title="fim do emprestimo")
    titulo: str = Field(title="titulo")
    descricao: str = Field(title="Descrição")
    participantes: str = Field(title="participantes")
    responsavel: Usuario = Relationship()
    responsavel_id: int = Field(foreign_key="usuario.id")
