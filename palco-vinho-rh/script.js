document.addEventListener('DOMContentLoaded', () => {
    // Inicializa animações focadas em performance via IntersectionObserver nativo
    initScrollAnimations();
    initTimelineScroll();
    initPhoneInput();
});

/**
 * Animação "Lazy Reveal" em Scroll
 * Aplica classe .is-visible e realiza a transição leve sem onScroll callbacks custosos.
 */
function initScrollAnimations() {
    const observerOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.15
    };

    const observer = new IntersectionObserver((entries, obs) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                // Desconecta a observação do item atual após a rimeira visualização
                obs.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Fade da esquerda para a direita (Tópicos da Seção 3)
    const fadeLeftElements = document.querySelectorAll('.js-fade-left');
    fadeLeftElements.forEach(el => observer.observe(el));

    // Scale Up para items da Timeline (Seção 4)
    const scaleInElements = document.querySelectorAll('.js-scale-in');
    scaleInElements.forEach(el => observer.observe(el));
}

/**
 * Lógica do Scroll Progress (Fill progress bar color inside section 4)
 */
function initTimelineScroll() {
    const timelineContainer = document.querySelector('.timeline-container');
    const timelineFill = document.getElementById('timeline-fill');
    const steps = document.querySelectorAll('.timeline-step');

    if (!timelineContainer || !timelineFill) return;

    let isRunning = false;
    window.addEventListener('scroll', () => {
        if (!isRunning) {
            window.requestAnimationFrame(() => {
                const containerRect = timelineContainer.getBoundingClientRect();
                const triggerPoint = window.innerHeight / 2;
                const startOffset = containerRect.top - triggerPoint;
                const totalHeight = containerRect.height;

                if (startOffset < 0) {
                    let percentage = (Math.abs(startOffset) / totalHeight) * 100;
                    if (percentage > 100) percentage = 100;
                    if (percentage < 0) percentage = 0;

                    timelineFill.style.height = `${percentage}%`;

                    steps.forEach((step) => {
                        const stepRect = step.getBoundingClientRect();
                        if (stepRect.top < triggerPoint + 60) {
                            step.classList.add('is-active');
                        } else {
                            step.classList.remove('is-active');
                        }
                    });
                } else {
                    timelineFill.style.height = '0%';
                    steps.forEach(step => step.classList.remove('is-active'));
                }
                isRunning = false;
            });
            isRunning = true;
        }
    }, { passive: true });
}

/**
 * Inicializa a funcionalidade de mascaras internacionais no campo de telefone
 */
function initPhoneInput() {
    if (typeof intlTelInput !== 'undefined') {
        document.querySelectorAll('input[type="tel"]').forEach(input => {
            input._iti = intlTelInput(input, {
                initialCountry: 'br',
                preferredCountries: ['br', 'us', 'pt'],
                separateDialCode: true,
                strictMode: true,
                loadUtilsOnInit: 'https://cdn.jsdelivr.net/npm/intl-tel-input@24.6.0/build/js/utils.js'
            });
        });
    }
}
