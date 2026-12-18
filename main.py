from contextlib import asynccontextmanager
from datetime import date, time
from decimal import Decimal

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlmodel import select

from database import SessionDep, criarBancoTabelas
from models import Usuario, Instrumentos, Reserva

@asynccontextmanager
async def lifespan(app: FastAPI):
    criarBancoTabelas()
    yield


app = FastAPI(title="Music Room Mananger (MRM)", lifespan=lifespan)
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

#===========================================================
#======================== GETS =============================
#===========================================================

@app.get("/")
async def pagInicio(request: Request):
    return templates.TemplateResponse(request=request, name="inicio.html")

@app.get("/MRM/{usuario_id}", response_class=HTMLResponse)
async def pagHome(request: Request, session: SessionDep, usuario_id: int):
    usuario = session.get(Usuario, usuario_id)
    if usuario:
        reservas = session.exec(select(Reserva).order_by(Reserva.data_emprestimo)).all()
        instrumentos = session.exec(select(Instrumentos).order_by(Instrumentos.nome)).all()

        return templates.TemplateResponse(request=request, name="index.html", context={"usuario": usuario, "reservas": reservas, "instrumentos": instrumentos})
    else:
        return templates.TemplateResponse(request=request, name="pagLogin.html")

@app.get("/cadastroUsuario")
async def pagCadUser(request: Request):
    return templates.TemplateResponse(request=request, name="cadUser.html")

@app.get("/cadastroRegistro/{usuario_id}")
async def pagCadRegistro(request: Request, usuario_id: int, session: SessionDep):
    usuario = session.get(Usuario, usuario_id)
    return templates.TemplateResponse(request=request, name="cadRegistro.html", context={"usuario": usuario})

@app.get("/abrirLogin")
async def pagLogin(request: Request):
    return templates.TemplateResponse(request=request, name="login.html")

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ DELETS ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

@app.get("/removerAgenda/{reserva_id}/{usuario_id}")
async def removerReserva(session: SessionDep, reserva_id: int, usuario_id: int):
    reserva = session.get(Reserva, reserva_id)
    usuario = session.get(Usuario, usuario_id)
    if reserva:
        session.delete(reserva)
        session.commit()

        return RedirectResponse(url=f"/MRM/{usuario.id}", status_code=303)
    else:
        return RedirectResponse(url=f"/MRM/{usuario.id}", status_code=303)

#===========================================================
#======================= POSTS =============================                                         
#===========================================================

@app.post("/fazerLogin")
async def fazerLogin(session: SessionDep, user: str = Form(...), senha: str = Form(...)):
    usuario = session.exec(select(Usuario).where(Usuario.user == user)).first()
    if usuario:
        if usuario.senha == senha:
            return RedirectResponse(url=f"/MRM/{usuario.id}", status_code=303)
        else:
            return RedirectResponse(url="/", status_code=303)
    else:
        return RedirectResponse(url="/", status_code=303)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ REGISTROS ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

@app.post("/registrarUsuario")
async def registrarUsuario(session: SessionDep, user: str = Form(...), nome: str = Form(...), senha: str = Form(...)):
    usuario_existente = session.exec(select(Usuario).where(Usuario.nome == nome)).first()
    if usuario_existente:
        return RedirectResponse(url="/", status_code=303)
    
    usuario = Usuario(user=user, nome=nome, senha=senha, tipo_conta="aluno")
    session.add(usuario)
    session.commit()

    return RedirectResponse(url="/", status_code=303)

@app.post("/registrarAgenda/{usuario_id}")
async def registrarAgenda(session: SessionDep, usuario_id: int, data_emprestimo: date = Form(...), horario_inicio: time = Form(...), horario_fim: time = Form(...), titulo: str = Form(...), descricao: str = Form(...), participantes: str = Form(...)):
    reserva = Reserva(data_emprestimo=data_emprestimo, horario_inicio=horario_inicio, horario_fim=horario_fim, titulo=titulo, descricao=descricao, participantes=participantes, responsavel_id=usuario_id)

    session.add(reserva)
    session.commit()

    return RedirectResponse(url=f"/MRM/{usuario_id}", status_code=303)