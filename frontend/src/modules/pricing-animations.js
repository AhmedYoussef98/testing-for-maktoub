/**
 * Pricing Page Animations
 * Implements GSAP effects for entrance, hover physics, and interactivity
 */

document.addEventListener('DOMContentLoaded', () => {
    // wait for images/fonts if necessary, but DOMContentLoaded is usually enough for layout
    initAnimations();
});

function initAnimations() {
    registerGSAPPlugins();
    animateEntrance();
    initTiltEffect();
    initMagneticButtons();
    initGlowEffect();
}

function registerGSAPPlugins() {
    gsap.registerPlugin(ScrollTrigger);
}

// 1. Entrance Animations
function animateEntrance() {
    const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });

    // Header text
    tl.from('.sub-headline', {
        y: 30,
        opacity: 0,
        duration: 0.8
    })
        .from('.main-headline', {
            y: 30,
            opacity: 0,
            duration: 0.8
        }, '-=0.6');

    // Cards Stagger
    tl.from('.pricing-card', {
        y: 100,
        opacity: 0,
        duration: 1,
        stagger: 0.15,
        ease: 'back.out(1.2)' // Slight bounce
    }, '-=0.4');

    // Footer help
    tl.from('.pricing-footer-help', {
        opacity: 0,
        y: 20,
        duration: 0.8
    }, '-=0.6');
}

// 2. 3D Tilt Effect
function initTiltEffect() {
    const cards = document.querySelectorAll('[data-tilt]');

    cards.forEach(card => {
        card.addEventListener('mousemove', (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;

            // Calculate rotation based on cursor position
            // Center of card is 0, edges are -Max / +Max
            const xPct = (x / rect.width) - 0.5;
            const yPct = (y / rect.height) - 0.5;

            // Max rotation degrees
            const xRot = yPct * -10; // Rotate around X axis (up/down)
            const yRot = xPct * 10;  // Rotate around Y axis (left/right)

            gsap.to(card, {
                transformPerspective: 1000,
                rotationX: xRot,
                rotationY: yRot,
                scale: 1.02,
                duration: 0.5,
                ease: 'power2.out'
            });
        });

        card.addEventListener('mouseleave', () => {
            gsap.to(card, {
                rotationX: 0,
                rotationY: 0,
                scale: 1,
                duration: 0.5,
                ease: 'power2.out'
            });
        });
    });
}

// 3. Mouse-following Glow
function initGlowEffect() {
    const cards = document.querySelectorAll('.pricing-card');

    cards.forEach(card => {
        const glow = card.querySelector('.card-glow');
        if (!glow) return;

        card.addEventListener('mousemove', (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;

            gsap.to(glow, {
                x: x - 300, // Center the 600x600 glow
                y: y - 300,
                opacity: 0.4,
                duration: 0.2, // Quick follow
                ease: 'power2.out'
            });
        });

        card.addEventListener('mouseleave', () => {
            gsap.to(glow, {
                opacity: 0,
                duration: 0.5
            });
        });
    });
}

// 4. Magnetic Buttons
function initMagneticButtons() {
    const buttons = document.querySelectorAll('.magnetic-btn');

    buttons.forEach(btn => {
        btn.addEventListener('mousemove', (e) => {
            const rect = btn.getBoundingClientRect();
            const x = e.clientX - rect.left - rect.width / 2;
            const y = e.clientY - rect.top - rect.height / 2;

            gsap.to(btn, {
                x: x * 0.3, // Move 30% of cursor distance for magnetic feel
                y: y * 0.3,
                duration: 0.3,
                ease: 'power2.out'
            });
        });

        btn.addEventListener('mouseleave', () => {
            gsap.to(btn, {
                x: 0,
                y: 0,
                duration: 0.5,
                ease: 'elastic.out(1, 0.3)' // Elastic return
            });
        });
    });
}
