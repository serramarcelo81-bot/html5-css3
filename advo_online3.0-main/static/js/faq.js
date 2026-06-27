const perguntas = document.querySelectorAll(".faq-question");

perguntas.forEach(pergunta => {

    pergunta.addEventListener("click", () => {

        const resposta = pergunta.nextElementSibling;
        const icon = pergunta.querySelector(".icon");

        if(resposta.style.maxHeight){

            resposta.style.maxHeight = null;
            icon.textContent = "+";

        }else{

            resposta.style.maxHeight = resposta.scrollHeight + "px";
            icon.textContent = "-";

        }

    });

});

    const botoesSimplificar = document.querySelectorAll(".simplificar-btn");

botoesSimplificar.forEach(botao => {

    botao.addEventListener("click", () => {

        const textoSimplificado =
            botao.nextElementSibling;

        const faqAnswer =
            botao.parentElement;

        if(textoSimplificado.style.display === "block"){

            textoSimplificado.style.display = "none";

            botao.textContent = "Simplificar Linguagem";

        }else{

            textoSimplificado.style.display = "block";

            botao.textContent = "Ocultar Simplificação";

        }

        /* RECALCULAR ALTURA */
        faqAnswer.style.maxHeight =
            faqAnswer.scrollHeight + "px";

    });

});
