// =========================================
// TYPING EFFECT
// =========================================

const typingText = [
    "Data Analytics Enthusiast",
    "Business Intelligence Learner",
    "Python Developer",
    "Dashboard Creator",
    "Future Data Analyst"
];

let textIndex = 0;
let charIndex = 0;
let isDeleting = false;

const typingElement = document.getElementById("typing");

function typeEffect() {

    const currentText = typingText[textIndex];

    if (!isDeleting) {
        typingElement.textContent =
            currentText.substring(0, charIndex + 1);

        charIndex++;

        if (charIndex === currentText.length) {
            isDeleting = true;

            setTimeout(typeEffect, 1500);
            return;
        }
    }
    else {

        typingElement.textContent =
            currentText.substring(0, charIndex - 1);

        charIndex--;

        if (charIndex === 0) {

            isDeleting = false;

            textIndex++;

            if (textIndex >= typingText.length) {
                textIndex = 0;
            }
        }
    }

    setTimeout(typeEffect, isDeleting ? 50 : 100);
}

typeEffect();


// =========================================
// ANIMATED COUNTERS
// =========================================

function animateCounter(id, target) {

    let counter = document.getElementById(id);

    let current = 0;

    let increment = target / 100;

    let interval = setInterval(() => {

        current += increment;

        if (current >= target) {

            current = target;

            clearInterval(interval);
        }

        counter.innerText =
            Math.floor(current);

    }, 20);
}

window.addEventListener("load", () => {

    animateCounter("taskCount", 5);
    animateCounter("chartCount", 25);
    animateCounter("reportCount", 15);
    animateCounter("skillCount", 12);

});


// =========================================
// REVEAL ANIMATION
// =========================================

const revealElements =
    document.querySelectorAll(".reveal");

function revealSections() {

    revealElements.forEach((element) => {

        const windowHeight =
            window.innerHeight;

        const revealTop =
            element.getBoundingClientRect().top;

        const revealPoint = 100;

        if (revealTop <
            windowHeight - revealPoint) {

            element.classList.add("active");
        }

    });

}

window.addEventListener(
    "scroll",
    revealSections
);

revealSections();


// =========================================
// SCROLL PROGRESS BAR
// =========================================

window.addEventListener("scroll", () => {

    const scrollTop =
        document.documentElement.scrollTop;

    const scrollHeight =
        document.documentElement.scrollHeight -
        document.documentElement.clientHeight;

    const progress =
        (scrollTop / scrollHeight) * 100;

    document.getElementById(
        "scrollProgress"
    ).style.width = progress + "%";

});


// =========================================
// BACK TO TOP BUTTON
// =========================================

const topButton =
    document.getElementById("topBtn");

window.addEventListener("scroll", () => {

    if (
        document.body.scrollTop > 300 ||
        document.documentElement.scrollTop > 300
    ) {

        topButton.style.display = "block";

    }
    else {

        topButton.style.display = "none";
    }

});

topButton.addEventListener("click", () => {

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });

});


// =========================================
// PROJECT CARD HOVER GLOW
// =========================================

const cards =
    document.querySelectorAll(".project-card");

cards.forEach((card) => {

    card.addEventListener("mousemove",
        (e) => {

            const rect =
                card.getBoundingClientRect();

            const x =
                e.clientX - rect.left;

            const y =
                e.clientY - rect.top;

            card.style.background =
                `radial-gradient(
                circle at ${x}px ${y}px,
                rgba(88, 120, 134, 0.18),
                rgba(158, 81, 81, 0.05)
                )`;
        });

    card.addEventListener("mouseleave",
        () => {

            card.style.background =
                "rgba(80, 38, 38, 0.05)";
        });

});


// =========================================
// PARALLAX HERO EFFECT
// =========================================

window.addEventListener("mousemove", (e) => {

    const avatar =
        document.querySelector(".avatar-circle");

    if (avatar) {

        const x =
            (window.innerWidth / 2 - e.pageX) / 40;

        const y =
            (window.innerHeight / 2 - e.pageY) / 40;

        avatar.style.transform =
            `translate(${x}px, ${y}px)`;
    }

});


// =========================================
// RANDOM FLOATING PARTICLES
// =========================================

const particlesContainer =
    document.getElementById("particles");

for (let i = 0; i < 40; i++) {

    const particle =
        document.createElement("span");

    particle.classList.add("particle");

    const size =
        Math.random() * 8 + 2;

    particle.style.width =
        `${size}px`;

    particle.style.height =
        `${size}px`;

    particle.style.left =
        `${Math.random() * 100}%`;

    particle.style.top =
        `${Math.random() * 100}%`;

    particle.style.animationDuration =
        `${Math.random() * 10 + 10}s`;

    particlesContainer.appendChild(
        particle
    );
}


// =========================================
// SMOOTH NAVIGATION
// =========================================

document.querySelectorAll(
    'a[href^="#"]'
).forEach(anchor => {

    anchor.addEventListener(
        "click",
        function (e) {

            e.preventDefault();

            document.querySelector(
                this.getAttribute("href")
            ).scrollIntoView({

                behavior: "smooth"

            });

        }
    );

});


// =========================================
// LOADING ANIMATION
// =========================================

window.addEventListener("load", () => {

    document.body.classList.add(
        "loaded"
    );

});
document
.getElementById("downloadBtn")
.addEventListener("click",()=>{

window.print();

});


// =========================================
// CONSOLE MESSAGE
// =========================================

console.log(
`
==================================
 Tanniru Ananth Kumar
 Data Analytics Portfolio
==================================
`
);