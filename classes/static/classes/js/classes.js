// Classes JavaScript para FitZone Gym

document.addEventListener('DOMContentLoaded', function() {
    // Animación de entrada para las cards
    const cards = document.querySelectorAll('.class-card');
    
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        
        setTimeout(() => {
            card.style.transition = 'all 0.5s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 100);
    });

    // Formulario de filtros - validación
    const filterForm = document.querySelector('.filter-form');
    if (filterForm) {
        filterForm.addEventListener('submit', function(e) {
            const instructor = document.querySelector('input[name="instructor"]').value;
            const duration = document.querySelector('input[name="duration"]').value;
            
            if (!instructor && !duration) {
                e.preventDefault();
                alert('Por favor, ingresa al menos un criterio de búsqueda.');
                return false;
            }
        });
    }

    // Tooltips de Bootstrap
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Efecto parallax suave en banner
    const banners = document.querySelectorAll('.page-banner');
    window.addEventListener('scroll', function() {
        const scrolled = window.pageYOffset;
        banners.forEach(banner => {
            const rect = banner.getBoundingClientRect();
            if (rect.top < window.innerHeight && rect.bottom > 0) {
                banner.style.transform = `translateY(${scrolled * 0.2}px)`;
            }
        });
    });
});

