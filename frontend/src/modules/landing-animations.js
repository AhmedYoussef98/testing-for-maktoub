/**
 * Landing Page Animations Module
 * Maktoub - AI-Powered Arabic Letter Generator
 *
 * Uses GSAP with ScrollTrigger for immersive scroll-based animations
 */

const LandingAnimations = (() => {
    // ==================== Constants ====================
    const ANIMATION_DEFAULTS = {
        duration: 1,
        ease: 'power3.out',
        stagger: 0.1
    };

    // ==================== Private Variables ====================
    let isInitialized = false;

    // ==================== Private Functions ====================

    /**
     * Initialize GSAP and register plugins
     */
    function initGSAP() {
        if (typeof gsap === 'undefined') {
            console.error('GSAP is not loaded');
            return false;
        }

        gsap.registerPlugin(ScrollTrigger, ScrollToPlugin);

        // Set default ease for all animations
        gsap.defaults({
            ease: 'power3.out',
            duration: 0.8
        });

        // Configure ScrollTrigger defaults
        ScrollTrigger.defaults({
            toggleActions: 'play none none reverse'
        });

        console.log('GSAP initialized with ScrollTrigger and ScrollToPlugin');
        return true;
    }

    /**
     * Animate Navigation on scroll
     */
    function animateNavigation() {
        const nav = document.getElementById('mainNav');
        if (!nav) return;

        // Navigation scroll state
        ScrollTrigger.create({
            start: 'top -80',
            onUpdate: (self) => {
                if (self.scroll() > 80) {
                    nav.classList.add('scrolled');
                } else {
                    nav.classList.remove('scrolled');
                }
            }
        });

        // Initial nav animation - with clearProps to remove inline transforms after animation
        gsap.from('.nav-logo, .nav-links .nav-link, .nav-actions > *', {
            y: -30,
            opacity: 0,
            duration: 0.8,
            stagger: 0.1,
            delay: 0.3,
            ease: 'power2.out',
            clearProps: 'transform,opacity'  // Clear inline styles after animation completes
        });

        // Mobile menu toggle
        const mobileMenuBtn = document.getElementById('mobileMenuBtn');
        const mobileMenu = document.getElementById('mobileMenu');

        if (mobileMenuBtn && mobileMenu) {
            mobileMenuBtn.addEventListener('click', () => {
                mobileMenu.classList.toggle('active');

                if (mobileMenu.classList.contains('active')) {
                    gsap.from('.mobile-nav-link, .mobile-menu-actions > *', {
                        x: 30,
                        opacity: 0,
                        duration: 0.4,
                        stagger: 0.1,
                        ease: 'power2.out'
                    });
                }
            });

            // Close mobile menu on link click
            mobileMenu.querySelectorAll('a').forEach(link => {
                link.addEventListener('click', () => {
                    mobileMenu.classList.remove('active');
                });
            });
        }
    }

    /**
     * Hero Section - Cinematic Text Reveals with Parallax
     */
    function animateHeroSection() {
        const tl = gsap.timeline({ delay: 0.5 });

        // Parallax effect on background layers
        gsap.to('.hero-bg-1', {
            yPercent: 30,
            ease: 'none',
            scrollTrigger: {
                trigger: '.hero-section',
                start: 'top top',
                end: 'bottom top',
                scrub: 1
            }
        });

        gsap.to('.hero-bg-2', {
            yPercent: 15,
            ease: 'none',
            scrollTrigger: {
                trigger: '.hero-section',
                start: 'top top',
                end: 'bottom top',
                scrub: 0.5
            }
        });

        // Floating elements continuous animation with physics
        animateFloatingElements();

        // Subtitle reveal
        tl.to('.hero-subtitle', {
            y: 0,
            opacity: 1,
            duration: 0.8,
            ease: 'power2.out'
        });

        // Main title words reveal with physics-based motion
        const titleWords = document.querySelectorAll('.title-line .word');
        tl.to(titleWords, {
            y: 0,
            opacity: 1,
            duration: 1.2,
            stagger: 0.15,
            ease: 'expo.out'
        }, '-=0.4');

        // Highlight underline animation
        tl.to('.title-line .word.highlight::after', {
            scaleX: 1,
            duration: 0.8,
            ease: 'power2.out'
        }, '-=0.5');

        // Description fade up
        tl.to('.hero-description', {
            y: 0,
            opacity: 1,
            duration: 0.8
        }, '-=0.6');

        // CTA buttons
        tl.to('.hero-cta', {
            y: 0,
            opacity: 1,
            duration: 0.8
        }, '-=0.5');

        // Stats with counter animation
        tl.to('.hero-stats', {
            y: 0,
            opacity: 1,
            duration: 0.8,
            onComplete: animateCounters
        }, '-=0.5');

        // Scroll indicator
        tl.to('.scroll-indicator', {
            opacity: 1,
            duration: 0.6
        }, '-=0.2');

        return tl;
    }

    /**
     * Animate floating decorative elements with physics-like motion
     */
    function animateFloatingElements() {
        // Float 1 - Top right sparkles
        gsap.to('.float-1', {
            y: -30,
            x: 15,
            rotation: 15,
            duration: 4,
            repeat: -1,
            yoyo: true,
            ease: 'sine.inOut'
        });

        // Float 2 - Left folder
        gsap.to('.float-2', {
            y: 25,
            x: -10,
            rotation: -10,
            duration: 5,
            repeat: -1,
            yoyo: true,
            ease: 'sine.inOut',
            delay: 1
        });

        // Float 3 - Bottom right star
        gsap.to('.float-3', {
            y: -20,
            x: -15,
            rotation: 20,
            scale: 1.1,
            duration: 4.5,
            repeat: -1,
            yoyo: true,
            ease: 'sine.inOut',
            delay: 0.5
        });

        // Float 4 - Left clock
        gsap.to('.float-4', {
            y: 20,
            x: 10,
            rotation: -8,
            duration: 5.5,
            repeat: -1,
            yoyo: true,
            ease: 'sine.inOut',
            delay: 1.5
        });

        // Parallax floating elements on scroll
        gsap.to('.floating-elements', {
            yPercent: 50,
            ease: 'none',
            scrollTrigger: {
                trigger: '.hero-section',
                start: 'top top',
                end: 'bottom top',
                scrub: 0.5
            }
        });
    }

    /**
     * Animate stat counters with locale formatting
     */
    function animateCounters() {
        const counters = document.querySelectorAll('.stat-number[data-count]');

        counters.forEach(counter => {
            const target = parseInt(counter.getAttribute('data-count'));
            const duration = 2.5;

            const obj = { value: 0 };

            gsap.to(obj, {
                value: target,
                duration: duration,
                ease: 'power2.out',
                onUpdate: () => {
                    // Format number with Arabic locale
                    counter.textContent = Math.round(obj.value).toLocaleString('ar-SA');
                }
            });
        });
    }

    /**
     * Features Section - Scroll-triggered Card Animations
     */
    function animateFeaturesSection() {
        // Section header
        gsap.to('.section-header', {
            scrollTrigger: {
                trigger: '.section-header',
                start: 'top 85%'
            },
            y: 0,
            opacity: 1,
            duration: 1,
            ease: 'power3.out'
        });

        // Feature cards with stagger
        const cards = document.querySelectorAll('.feature-card');

        cards.forEach((card, index) => {
            gsap.to(card, {
                scrollTrigger: {
                    trigger: card,
                    start: 'top 90%'
                },
                y: 0,
                opacity: 1,
                duration: 0.8,
                delay: index * 0.1,
                ease: 'power3.out'
            });

            // Enhanced hover animation
            card.addEventListener('mouseenter', () => {
                gsap.to(card.querySelector('.feature-icon'), {
                    scale: 1.15,
                    rotation: 8,
                    duration: 0.4,
                    ease: 'back.out(1.7)'
                });

                gsap.to(card.querySelector('.feature-glow'), {
                    opacity: 1,
                    duration: 0.3
                });
            });

            card.addEventListener('mouseleave', () => {
                gsap.to(card.querySelector('.feature-icon'), {
                    scale: 1,
                    rotation: 0,
                    duration: 0.4,
                    ease: 'power2.out'
                });

                gsap.to(card.querySelector('.feature-glow'), {
                    opacity: 0,
                    duration: 0.3
                });
            });
        });
    }

    /**
     * CTA Section - Attention-grabbing Animation
     */
    function animateCTASection() {
        const ctaContent = document.querySelector('.cta-content');

        // Scale in animation
        gsap.to(ctaContent, {
            scrollTrigger: {
                trigger: '.cta-section',
                start: 'top 75%'
            },
            scale: 1,
            opacity: 1,
            duration: 1,
            ease: 'back.out(1.4)'
        });

        // Pulsing glow effect on CTA card
        ScrollTrigger.create({
            trigger: '.cta-section',
            start: 'top 75%',
            onEnter: () => {
                gsap.to('.cta-content', {
                    boxShadow: '0 30px 80px rgba(30, 168, 150, 0.4)',
                    duration: 2,
                    repeat: -1,
                    yoyo: true,
                    ease: 'sine.inOut'
                });
            }
        });

        // Animated highlight text color pulse
        ScrollTrigger.create({
            trigger: '.cta-section',
            start: 'top 75%',
            onEnter: () => {
                gsap.to('.highlight-animated', {
                    color: '#67E1CB',
                    duration: 1.5,
                    repeat: -1,
                    yoyo: true,
                    ease: 'sine.inOut'
                });
            }
        });

        // CTA buttons hover enhancements
        const ctaPrimaryBtn = document.querySelector('.btn-cta-primary');
        if (ctaPrimaryBtn) {
            ctaPrimaryBtn.addEventListener('mouseenter', () => {
                gsap.to(ctaPrimaryBtn.querySelector('svg'), {
                    x: -8,
                    duration: 0.3,
                    ease: 'power2.out'
                });
            });

            ctaPrimaryBtn.addEventListener('mouseleave', () => {
                gsap.to(ctaPrimaryBtn.querySelector('svg'), {
                    x: 0,
                    duration: 0.3,
                    ease: 'power2.out'
                });
            });
        }
    }

    /**
     * Smooth scroll for anchor links
     */
    function initSmoothScroll() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', (e) => {
                const href = anchor.getAttribute('href');
                if (href === '#') return;

                e.preventDefault();
                const target = document.querySelector(href);

                if (target) {
                    // Close mobile menu if open
                    const mobileMenu = document.getElementById('mobileMenu');
                    if (mobileMenu) {
                        mobileMenu.classList.remove('active');
                    }

                    gsap.to(window, {
                        duration: 1,
                        scrollTo: {
                            y: target,
                            offsetY: 80
                        },
                        ease: 'power3.inOut'
                    });
                }
            });
        });
    }

    /**
     * Button hover animations
     */
    function initButtonAnimations() {
        // Hero primary button
        const heroPrimaryBtn = document.querySelector('.btn-hero-primary');
        if (heroPrimaryBtn) {
            heroPrimaryBtn.addEventListener('mouseenter', () => {
                gsap.to(heroPrimaryBtn.querySelector('svg'), {
                    rotation: 15,
                    scale: 1.2,
                    duration: 0.3,
                    ease: 'back.out(1.7)'
                });
            });

            heroPrimaryBtn.addEventListener('mouseleave', () => {
                gsap.to(heroPrimaryBtn.querySelector('svg'), {
                    rotation: 0,
                    scale: 1,
                    duration: 0.3,
                    ease: 'power2.out'
                });
            });
        }

        // Hero secondary button
        const heroSecondaryBtn = document.querySelector('.btn-hero-secondary');
        if (heroSecondaryBtn) {
            heroSecondaryBtn.addEventListener('mouseenter', () => {
                gsap.to(heroSecondaryBtn.querySelector('svg'), {
                    y: 6,
                    duration: 0.3,
                    repeat: -1,
                    yoyo: true,
                    ease: 'sine.inOut'
                });
            });

            heroSecondaryBtn.addEventListener('mouseleave', () => {
                gsap.killTweensOf(heroSecondaryBtn.querySelector('svg'));
                gsap.to(heroSecondaryBtn.querySelector('svg'), {
                    y: 0,
                    duration: 0.2
                });
            });
        }
    }

    /**
     * Scroll-based parallax for section backgrounds
     */
    function initParallaxBackgrounds() {
        // Features section subtle parallax
        gsap.to('.features-section', {
            backgroundPositionY: '30%',
            ease: 'none',
            scrollTrigger: {
                trigger: '.features-section',
                start: 'top bottom',
                end: 'bottom top',
                scrub: 1
            }
        });

        // CTA gradient movement
        gsap.to('.cta-gradient', {
            backgroundPosition: '100% 50%',
            ease: 'none',
            scrollTrigger: {
                trigger: '.cta-section',
                start: 'top bottom',
                end: 'bottom top',
                scrub: 1
            }
        });
    }

    /**
     * Performance optimization - pause off-screen animations
     */
    function initPerformanceOptimizations() {
        // Pause floating animations when hero section is out of view
        ScrollTrigger.create({
            trigger: '.hero-section',
            start: 'bottom top',
            end: 'top bottom',
            onLeave: () => {
                gsap.globalTimeline.getChildren().forEach(tween => {
                    if (tween.vars && tween.targets &&
                        tween.targets().some(t => t.classList && t.classList.contains('floating-element'))) {
                        tween.pause();
                    }
                });
            },
            onEnterBack: () => {
                gsap.globalTimeline.getChildren().forEach(tween => {
                    if (tween.vars && tween.targets &&
                        tween.targets().some(t => t.classList && t.classList.contains('floating-element'))) {
                        tween.play();
                    }
                });
            }
        });
    }

    /**
     * Initialize all animations
     */
    function init() {
        if (isInitialized) {
            console.log('LandingAnimations already initialized');
            return;
        }

        // Wait for DOM to be ready
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', setup);
        } else {
            setup();
        }
    }

    function setup() {
        console.log('Initializing Landing Page Animations...');

        // Initialize GSAP
        if (!initGSAP()) {
            console.error('Failed to initialize GSAP');
            return;
        }

        // Initialize all animation modules
        animateNavigation();
        animateHeroSection();
        animateFeaturesSection();
        animateCTASection();
        initSmoothScroll();
        initButtonAnimations();
        initParallaxBackgrounds();
        initPerformanceOptimizations();

        isInitialized = true;
        console.log('Landing Page Animations initialized successfully');
    }

    /**
     * Refresh ScrollTrigger (useful after dynamic content changes)
     */
    function refresh() {
        if (typeof ScrollTrigger !== 'undefined') {
            ScrollTrigger.refresh();
        }
    }

    /**
     * Kill all animations (cleanup)
     */
    function destroy() {
        if (typeof ScrollTrigger !== 'undefined') {
            ScrollTrigger.getAll().forEach(trigger => trigger.kill());
        }
        gsap.killTweensOf('*');
        isInitialized = false;
    }

    // ==================== Public API ====================
    return {
        init,
        refresh,
        destroy,
        animateCounters
    };
})();

// Auto-initialize when script loads
LandingAnimations.init();

// Export for global access
if (typeof window !== 'undefined') {
    window.LandingAnimations = LandingAnimations;
}
