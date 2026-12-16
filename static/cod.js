const largura_dispositivo = document.documentElement.clientWidth;
const dadosDeOcupacao = document.querySelector(".dadosdeocupacao")
const entradadDeDados = document.querySelector(".entradadedados");
const itens = document.querySelector(".itens");
const header = document.querySelector("header");

function ajustarLargura() {
    if (largura_dispositivo < 500){
        header.style.flexDirection="column";
        header.style.gap = "20vh"
        dadosDeOcupacao.style.minWidth = largura_dispositivo;
        entradadDeDados.style.minWidth = largura_dispositivo;
        itens.style.minWidth = largura_dispositivo;
    }

    if (dadosDeOcupacao.clientHeight >   1000){
        dadosDeOcupacao.style.flexDirection="row";
    } else{
        dadosDeOcupacao.style.flexDirection="column";
    }
}

ajustarLargura();
window.addEventListener("resize", ajustarLargura);