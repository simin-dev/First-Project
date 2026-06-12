let currentIndex = 0;
const slides = document.querySelector('.slides');
const totalSlides = document.querySelectorAll('.slide').length;

function showNextSlide() {
    currentIndex = (currentIndex + 1) % totalSlides; // تغییر به اسلاید بعدی
    slides.style.transform = "translateX(-" + (currentIndex * 100) + "%)"; // رشته معمولی
}

function showPrevSlide() {
    currentIndex = (currentIndex - 1 + totalSlides) % totalSlides; // تغییر به اسلاید قبلی
    slides.style.transform = "translateX(-" + (currentIndex * 100) + "%)"; // رشته معمولی
}

// اجرای خودکار اسلایدر
setInterval(showNextSlide, 5000); // تغییر هر 5 ثانیه