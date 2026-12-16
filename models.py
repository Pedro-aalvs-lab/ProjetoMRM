from datetime import date, time
from sqlmodel import SQLModel, Field, Relationship

class Usuario(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nome: str = Field(title="Nome do Usuário")
    tipo_conta: str = Field(default="aluno", title="Tipo da Conta")

class Sala_de_musica:
    id: int | None = Field(default=None, primary_key=True)

class instrumentos:
    id: int | None = Field(default=None, primary_key=True)
    nome: str = Field(title="Nome do insrumento")
    salaDeMusica: Sala_de_musica = Relationship()
    salaDeMusica_id: int = Field(foreign_key="salaDeMusica.id")

class Emprestimo_Chave:
    id: int | None = Field(default=None, primary_key=True)
    usuario: Usuario = Relationship()
    usuario_id: int = Field(foreign_key="usuario.id")
    data_emprestimo: date = Field(default_factory=date.today, title="data do emprestimo")
    horario_emprestimo: time = Field(title="horário do emprestimo")

class Reserva:
    id: int | None = Field(default=None, primary_key=True)
    data_emprestimo: date = Field(default_factory=date.today, title="data da reserva")
    descricao: str = Field(title="Descrição")
    participantes: str = Field(title="participantes")
    responsavel: Usuario = Relationship()
    responsavel_id: int = Field(foreign_key="responsavel.id")
