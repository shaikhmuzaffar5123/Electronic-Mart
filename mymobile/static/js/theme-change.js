(function () {
    const toggleSwitch = document.querySelector(
        '.theme-switch input[type="checkbox"]'
    );

    const currentTheme = localStorage.getItem('theme');

    if (currentTheme) {
        document.documentElement.setAttribute('data-theme', currentTheme);

        if (toggleSwitch) {
            toggleSwitch.checked = currentTheme === 'dark';
        }
    }

    function switchTheme(e) {
        const theme = e.target.checked ? 'dark' : 'light';

        document.documentElement.setAttribute('data-theme', theme);
        localStorage.setItem('theme', theme);
    }

    if (toggleSwitch) {
        toggleSwitch.addEventListener('change', switchTheme, false);
    }
})();