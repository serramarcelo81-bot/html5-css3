const imagens = document.querySelector('.conteiner_imagens');
const slides = document.querySelectorAll('.slide');
const radios = document.querySelectorAll('.indicadores input');

let index = 0;
let intervalo;

/* ATUALIZA SLIDE */
function atualizarSlide() {
    imagens.style.transform = `translateX(-${index * 100}%)`;

    radios.forEach(radio => radio.checked = false);

    radios[index].checked = true;
}

/* AUTO PLAY */
function proximoSlide() {

    index++;

    if(index >= slides.length){
        index = 0;
    }

    atualizarSlide();
}

/* INICIAR */
function iniciarAutoPlay() {

    intervalo = setInterval(() => {
        proximoSlide();
    }, 3000);

}

/* RADIO BUTTONS */
radios.forEach((radio, i) => {

    radio.addEventListener('click', () => {

        index = i;

        atualizarSlide();

        clearInterval(intervalo);

        iniciarAutoPlay();

    });

});

/* START */
iniciarAutoPlay();

