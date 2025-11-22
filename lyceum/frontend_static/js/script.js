document.addEventListener('DOMContentLoaded', () => {
    // === БУРГЕР (воппер кста) ===
    const burger = document.querySelector('.burger');
    const nav = document.querySelector('.nav');

    burger.addEventListener('click', () => {
        burger.classList.toggle('active');
        nav.classList.toggle('open');
    });

    // === дропДАУН ====
    document.querySelectorAll('.dropdown').forEach(dropdown => {
        const toggle = dropdown.querySelector('.dropdown-toggle');
        const menu = dropdown.querySelector('.dropdown-menu');
        const label = toggle.querySelector('.dropdown-label');

        toggle.addEventListener('click', (e) => {
            e.stopPropagation();
            dropdown.classList.toggle('open');
        });

        menu.querySelectorAll('a').forEach(item => {
            item.addEventListener('click', (e) => {
                e.preventDefault();

                label.textContent = item.textContent;

                dropdown.classList.remove('open');

                window.location.href = item.getAttribute('href');
            });
        });
    });

    // Закрываем меню при клике вне его
    document.addEventListener('click', () => {
        document.querySelectorAll('.dropdown.open').forEach(d => d.classList.remove('open'));
    });


    const slides = Array.from(document.querySelectorAll('.carousel-slide'));
    const prevBtn = document.querySelector('.carousel-btn.prev');
    const nextBtn = document.querySelector('.carousel-btn.next');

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

        // остальные остаются как и было после markAllHidden
    }

    prevBtn.addEventListener('click', () => {
        current = (current - 1 + n) % n;
        update();
    });

    nextBtn.addEventListener('click', () => {
        current = (current + 1) % n;
        update();
    });


    let startX = 0;
    let endX = 0;
    const threshold = 50;

    const viewport = document.querySelector('.carousel-viewport');

    if (viewport) {
        viewport.addEventListener('touchstart', (e) => {
            startX = e.touches[0].clientX;
        });

        viewport.addEventListener('touchmove', (e) => {
            endX = e.touches[0].clientX;
        });

        viewport.addEventListener('touchend', () => {
            const distance = endX - startX;
            if (Math.abs(distance) > threshold) {
                if (distance < 0) {
                    current = (current + 1) % n;
                    update();
                } else {
                    current = (current + 1) % n;
                    update();
                }
            }
            startX = endX = 0;
        });
    }

    function handleResize() {
        if (window.innerWidth < 768) {
            slides.forEach((s, i) => {
                s.classList.remove('is-left', 'is-right', 'is-hidden');
                s.classList.toggle('is-center', i === current);
                s.style.visibility = i === current ? 'visible' : 'hidden';
            });
        } else {
            update();
        }
    }

    window.addEventListener('resize', handleResize);

    update();
    handleResize();

    const serverIso = document.getElementById('server-time').serverTimeElem.dataset.serverTime;
    const serverDate = new Date(serverIso);
    const clientDate = new Date();
    const diffHours = Math.abs(clientDate - serverDate) / (1000 * 60 * 60);
    if (diffHours <= 24) {
        document.getElementById("year").textContent = clientDate.getFullYear();
    }

    fetch("{% url 'set_timezone' %}", {
        method: 'POST',
        headers: {
            'Content-Type': "application/json",
            'X-CSRFToken': "{{ csrf_token }}"
        },
        body: JSON.stringify({ timezone: Intl.DateTimeFormat().resolvedOptions().timeZone })
    });
});
