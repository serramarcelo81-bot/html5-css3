 // ABRIR MODAL

const botoes = document.querySelectorAll(".btn-vermais");

botoes.forEach(botao => {

    botao.addEventListener("click", () => {

        let id = botao.dataset.id;

        document.getElementById(
            "modalDireito" + id
        ).style.display = "flex";

    });

});


// FECHAR MODAL

const botoesFechar = document.querySelectorAll(".fechar");

botoesFechar.forEach(botao => {

    botao.addEventListener("click", () => {

        botao.closest(".modal").style.display = "none";

    });

});



        // BOTÃO SIMPLIFICAR

       const botoesSimplificar =
document.querySelectorAll(".btn-simplificar");

botoesSimplificar.forEach(botao => {

    botao.addEventListener("click", () => {

        const id = botao.dataset.id;

        const texto =
        document.getElementById("texto" + id);

        if(texto.style.display === "block"){

            texto.style.display = "none";

            botao.textContent =
            "Simplificar Linguagem";

        }else{

            texto.style.display = "block";

            botao.textContent =
            "Ocultar Simplificação";

        }

    });

});


        // FAQ

        const perguntas = document.querySelectorAll('.faq-question');

        perguntas.forEach(pergunta => {

            pergunta.addEventListener('click', () => {

                const resposta = pergunta.nextElementSibling;

                if(resposta.style.display === 'block'){

                    resposta.style.display = 'none';

                }else{

                    resposta.style.display = 'block';

                }

            });

        });
