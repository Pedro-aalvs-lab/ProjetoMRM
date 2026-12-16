from sqlmodel import SQLModel, create_engine, Session
from fastapi import Depends
from typing import Annotated

nome_banco = "MRM_DataBase.db"
CAM_banco = f"sqlite:///{nome_banco}"

engine = create_engine(CAM_banco, connect_args={"check_same_thread": False})

def criarBancoTabelas():
    SQLModel.metadata.create_all(engine)

def get_sessao():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_sessao)]
