const botaover = document.querySelector("#tiposenha");
const inputsenha = document.querySelector("#senha");

function mudar(){
    if (botaover.textContent == "Ver Senha"){
        botaover.textContent = "Esconder";
        inputsenha.setAttribute("type", "text");
    } else{
        botaover.textContent = "Ver Senha";
        inputsenha.setAttribute("type", "password");
    }
}