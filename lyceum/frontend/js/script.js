document.addEventListener('DOMContentLoaded', () => {
    const slides = Array.from(document.querySelectorAll('.carousel-slide'));
    const prevBtn = document.querySelector('.carousel-btn.prev');
    const nextBtn = document.querySelector('.carousel-btn.next');

    if (!slides.length) return;

    let current = 0;
    const n = slides.length;

    function markAllHidden() {
        slides.forEach(s => {
            s.classList.remove('is-center', 'is-left', 'is-right', 'is-hidden');
            s.classList.add('is-hidden');
            s.style.visibility = 'hidden';
        });
    }

    function update() {
        markAllHidden();

        // вычисляем индексы (по кругу)
        const left = (current - 1 + n) % n;
        const right = (current + 1) % n;

        const centerSlide = slides[current];
        const leftSlide = slides[left];
        const rightSlide = slides[right];

        // центр
        centerSlide.classList.remove('is-hidden');
        centerSlide.classList.add('is-center');
        centerSlide.style.visibility = 'visible';

        // слева
        leftSlide.classList.remove('is-hidden');
        leftSlide.classList.add('is-left');
        leftSlide.style.visibility = 'visible';

        // справа
        rightSlide.classList.remove('is-hidden');
        rightSlide.classList.add('is-right');
        rightSlide.style.visibility = 'visible';

        // остальные — скрыты (is-hidden), visibility остаётся hidden
    }

    prevBtn.addEventListener('click', () => {
        current = (current - 1 + n) % n;
        update();
    });

    nextBtn.addEventListener('click', () => {
        current = (current + 1) % n;
        update();
    });

    // свайп на тач-устройствах (легкий вариант)
    let startX = null;
    const viewport = document.querySelector('.carousel-viewport');
    viewport.addEventListener('touchstart', (e) => { startX = e.touches[0].clientX; });
    viewport.addEventListener('touchend', (e) => {
        if (startX === null) return;
        const endX = e.changedTouches[0].clientX;
        const diff = endX - startX;
        if (Math.abs(diff) > 40) {
            if (diff > 0) prevBtn.click(); else nextBtn.click();
        }
        startX = null;
    });

    update();
});
