document.addEventListener('DOMContentLoaded', () => {

    // --- SLIDE-IN MOBILE MENU LOGIC ---
    const mobileMenuButton = document.getElementById('mobile-menu-button');
    const closeMenuButton = document.getElementById('close-menu-button');
    const mobileMenu = document.getElementById('mobile-menu');
    const menuOverlay = document.getElementById('menu-overlay');

    const openMenu = () => {
        if (mobileMenu && menuOverlay) {
            mobileMenu.classList.remove('translate-x-full');
            menuOverlay.classList.remove('hidden');
            document.body.style.overflow = 'hidden';
        }
    };

    const closeMenu = () => {
        if (mobileMenu && menuOverlay) {
            mobileMenu.classList.add('translate-x-full');
            menuOverlay.classList.add('hidden');
            document.body.style.overflow = '';
        }
    };

    if (mobileMenuButton) mobileMenuButton.addEventListener('click', openMenu);
    if (closeMenuButton) closeMenuButton.addEventListener('click', closeMenu);
    if (menuOverlay) menuOverlay.addEventListener('click', closeMenu);

    const mobileNavLinks = document.querySelectorAll('#mobile-menu a');
    mobileNavLinks.forEach(link => {
        link.addEventListener('click', closeMenu);
    });

    // --- FAQ ACCORDION LOGIC ---
    // (This section is correct and remains)
    const faqItems = document.querySelectorAll('.faq-item');
    faqItems.forEach(item => {
        const question = item.querySelector('.faq-question');
        const answer = item.querySelector('.faq-answer');
        const icon = question.querySelector('span:last-child');
        if (question && answer && icon) {
            question.addEventListener('click', () => {
                const isHidden = answer.classList.contains('hidden');
                document.querySelectorAll('.faq-answer').forEach(ans => ans.classList.add('hidden'));
                document.querySelectorAll('.faq-question span:last-child').forEach(ic => ic.classList.remove('rotate-180'));
                if (isHidden) {
                    answer.classList.remove('hidden');
                    icon.classList.add('rotate-180');
                }
            });
        }
    });

    // --- DARK MODE LOGIC ---
    const darkModeToggles = [
        document.getElementById('darkModeToggle'),
        document.getElementById('darkModeToggleMobile')
    ];

    const setDarkMode = (isDark) => {
        if (isDark) {
            document.documentElement.classList.add('dark');
            localStorage.setItem('theme', 'dark');
            darkModeToggles.forEach(toggle => {
                if (toggle) {
                    toggle.querySelector('.dark\\:hidden').classList.add('hidden');
                    toggle.querySelector('.hidden.dark\\:inline').classList.remove('hidden');
                }
            });
        } else {
            document.documentElement.classList.remove('dark');
            localStorage.setItem('theme', 'light');
            darkModeToggles.forEach(toggle => {
                if (toggle) {
                    toggle.querySelector('.dark\\:hidden').classList.remove('hidden');
                    toggle.querySelector('.hidden.dark\\:inline').classList.add('hidden');
                }
            });
        }
    };

    // Initialize theme based on localStorage
    if (localStorage.getItem('theme') === 'dark') {
        setDarkMode(true);
    } else {
        setDarkMode(false);
    }

    const toggleTheme = () => {
        setDarkMode(!document.documentElement.classList.contains('dark'));
    };

    darkModeToggles.forEach(toggle => {
        if (toggle) toggle.addEventListener('click', toggleTheme);
    });
});