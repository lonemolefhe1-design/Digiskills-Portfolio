const navToggle = document .querySelector(`#nav-toggle`);
const navMenu = document .querySelector(`#navLinks`);

navToggle.addEventListener(`click`, function() {
    navMenu.classList.toggle(`open`);
});