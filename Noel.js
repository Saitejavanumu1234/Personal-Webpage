document.addEventListener('DOMContentLoaded', function() {
    // Mobile Menu Toggle
    const menuToggle = document.querySelector('.menu-toggle');
    const navLinks = document.querySelector('.nav-links');
    
    menuToggle.addEventListener('click', function() {
        navLinks.classList.toggle('active');
        this.querySelector('i').classList.toggle('fa-times');
    });
    
    // Close mobile menu when clicking a nav link
    document.querySelectorAll('.nav-links a').forEach(link => {
        link.addEventListener('click', () => {
            navLinks.classList.remove('active');
            menuToggle.querySelector('i').classList.remove('fa-times');
        });
    });
    
    // Sticky Navigation
    const navbar = document.querySelector('.navbar');
    window.addEventListener('scroll', function() {
        if (window.scrollY > 100) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });
    
    // Back to Top Button
    const backToTop = document.querySelector('.back-to-top');
    window.addEventListener('scroll', function() {
        if (window.scrollY > 300) {
            backToTop.classList.add('active');
        } else {
            backToTop.classList.remove('active');
        }
    });
    
    backToTop.addEventListener('click', function(e) {
        e.preventDefault();
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
    
    // Smooth Scrolling for Navigation Links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            
            const targetId = this.getAttribute('href');
            const targetElement = document.querySelector(targetId);
            
            if (targetElement) {
                window.scrollTo({
                    top: targetElement.offsetTop - 80,
                    behavior: 'smooth'
                });
            }
        });
    });
    
    // Animate Skill Bars on Scroll
    const skillBars = document.querySelectorAll('.skill-progress');
    
    function animateSkillBars() {
        skillBars.forEach(bar => {
            const width = bar.parentElement.previousElementSibling.lastElementChild.textContent;
            if (isElementInViewport(bar)) {
                bar.style.width = width;
            }
        });
    }
    
    function isElementInViewport(el) {
        const rect = el.getBoundingClientRect();
        return (
            rect.top >= 0 &&
            rect.left >= 0 &&
            rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
            rect.right <= (window.innerWidth || document.documentElement.clientWidth)
        );
    }
    
    window.addEventListener('scroll', animateSkillBars);
    animateSkillBars(); // Run once on page load
    
    // Animate Circular Progress Bars
    const circles = document.querySelectorAll('.stat-circle svg circle:nth-child(2)');
    
    circles.forEach(circle => {
        const percent = circle.parentElement.parentElement.getAttribute('data-percent');
        const circumference = 2 * Math.PI * 70;
        const offset = circumference - (percent / 100) * circumference;
        
        circle.style.strokeDashoffset = offset;
    });
    
    // Form Submission
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Get form values
            const name = document.getElementById('name').value;
            const email = document.getElementById('email').value;
            const subject = document.getElementById('subject').value;
            const message = document.getElementById('message').value;
            
            // Here you would typically send the form data to a server
            // For this example, we'll just log it and show an alert
            console.log({ name, email, subject, message });
            
            alert('Thank you for your message! I will get back to you soon.');
            contactForm.reset();
        });
    }
    
    // Typing Effect for Hero Section (optional)
    const titleElement = document.querySelector('.title');
    if (titleElement) {
        const titles = ['Full Stack Developer', 'Problem Solver', 'Web Enthusiast'];
        let currentIndex = 0;
        
        function typeWriter(text, i, cb) {
            if (i < text.length) {
                titleElement.textContent = text.substring(0, i + 1);
                setTimeout(() => typeWriter(text, i + 1, cb), 100);
            } else if (typeof cb == 'function') {
                setTimeout(cb, 1000);
            }
        }
        
        function deleteText(cb) {
            const text = titleElement.textContent;
            if (text.length > 0) {
                titleElement.textContent = text.substring(0, text.length - 1);
                setTimeout(() => deleteText(cb), 50);
            } else if (typeof cb == 'function') {
                setTimeout(cb, 500);
            }
        }
        
        function nextTitle() {
            currentIndex = (currentIndex + 1) % titles.length;
            const newTitle = titles[currentIndex];
            typeWriter(newTitle, 0, () => {
                setTimeout(() => deleteText(nextTitle), 2000);
            });
        }
        
        // Start the typing effect after a delay
        setTimeout(() => {
            deleteText(() => typeWriter(titles[0], 0, () => {
                setTimeout(() => deleteText(nextTitle), 2000);
            }));
        }, 1000);
    }
});