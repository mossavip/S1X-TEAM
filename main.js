// Main JavaScript file for S1X TEAM website

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all features
    initializeFormValidation();
    initializeAnimations();
    initializeAlerts();
    
    console.log('S1X TEAM Dashboard initialized successfully');
});

// Form validation
function initializeFormValidation() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const button = form.querySelector('button[type="submit"]');
            const inputs = form.querySelectorAll('input[required]');
            let isValid = true;
            
            // Check if all required fields are filled
            inputs.forEach(input => {
                if (!input.value.trim()) {
                    isValid = false;
                    showInputError(input, 'هذا الحقل مطلوب');
                } else {
                    clearInputError(input);
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                return false;
            }
            
            // Add loading state to button
            if (button) {
                button.classList.add('loading');
                button.disabled = true;
            }
        });
    });
}

// Show input error
function showInputError(input, message) {
    clearInputError(input);
    
    input.classList.add('is-invalid');
    
    const errorDiv = document.createElement('div');
    errorDiv.className = 'invalid-feedback';
    errorDiv.textContent = message;
    
    input.parentNode.appendChild(errorDiv);
}

// Clear input error
function clearInputError(input) {
    input.classList.remove('is-invalid');
    
    const errorDiv = input.parentNode.querySelector('.invalid-feedback');
    if (errorDiv) {
        errorDiv.remove();
    }
}

// Initialize animations
function initializeAnimations() {
    // Add fade-in animation to cards
    const cards = document.querySelectorAll('.feature-card');
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
            }
        });
    }, {
        threshold: 0.1
    });
    
    cards.forEach(card => {
        observer.observe(card);
    });
}

// Initialize alert auto-hide
function initializeAlerts() {
    const alerts = document.querySelectorAll('.alert');
    
    alerts.forEach(alert => {
        // Auto-hide alerts after 5 seconds
        setTimeout(() => {
            if (alert.parentNode) {
                alert.classList.remove('show');
                setTimeout(() => {
                    if (alert.parentNode) {
                        alert.remove();
                    }
                }, 150);
            }
        }, 5000);
    });
}

// Utility function to validate UID format
function validateUID(uid) {
    const uidPattern = /^\d{8,}$/;
    return uidPattern.test(uid);
}

// Utility function to validate access token format
function validateAccessToken(token) {
    return token && token.length > 10;
}

// Handle feature card hover effects
document.addEventListener('mouseover', function(e) {
    if (e.target.closest('.feature-card')) {
        const card = e.target.closest('.feature-card');
        card.style.transform = 'translateY(-5px) scale(1.02)';
    }
});

document.addEventListener('mouseout', function(e) {
    if (e.target.closest('.feature-card')) {
        const card = e.target.closest('.feature-card');
        card.style.transform = 'translateY(0) scale(1)';
    }
});

// Add smooth scrolling for internal links
document.addEventListener('click', function(e) {
    if (e.target.matches('a[href^="#"]')) {
        e.preventDefault();
        
        const targetId = e.target.getAttribute('href').substring(1);
        const targetElement = document.getElementById(targetId);
        
        if (targetElement) {
            targetElement.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    }
});

// Handle form input focus effects
document.addEventListener('focus', function(e) {
    if (e.target.matches('input, textarea')) {
        e.target.parentNode.classList.add('focused');
    }
}, true);

document.addEventListener('blur', function(e) {
    if (e.target.matches('input, textarea')) {
        e.target.parentNode.classList.remove('focused');
    }
}, true);

// Add copy to clipboard functionality
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        showNotification('تم نسخ النص بنجاح', 'success');
    }).catch(function() {
        showNotification('فشل في نسخ النص', 'error');
    });
}

// Show notification
function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type === 'error' ? 'danger' : type} alert-dismissible fade show position-fixed`;
    alertDiv.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(alertDiv);
    
    // Auto-hide after 3 seconds
    setTimeout(() => {
        if (alertDiv.parentNode) {
            alertDiv.classList.remove('show');
            setTimeout(() => {
                if (alertDiv.parentNode) {
                    alertDiv.remove();
                }
            }, 150);
        }
    }, 3000);
}

// Initialize tooltips if Bootstrap is available
if (typeof bootstrap !== 'undefined') {
    document.addEventListener('DOMContentLoaded', function() {
        var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        var tooltipList = tooltipTriggerList.map(function(tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    });
}

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl + L to focus on login form
    if (e.ctrlKey && e.key === 'l') {
        e.preventDefault();
        const usernameInput = document.getElementById('username');
        if (usernameInput) {
            usernameInput.focus();
        }
    }
    
    // Escape to clear all form inputs
    if (e.key === 'Escape') {
        const inputs = document.querySelectorAll('input[type="text"], input[type="password"]');
        inputs.forEach(input => {
            input.value = '';
            clearInputError(input);
        });
    }
});

// Performance monitoring
window.addEventListener('load', function() {
    const loadTime = performance.now();
    console.log(`S1X TEAM Dashboard loaded in ${Math.round(loadTime)}ms`);
});

// Error handling for unhandled promise rejections
window.addEventListener('unhandledrejection', function(e) {
    console.error('Unhandled promise rejection:', e.reason);
    showNotification('حدث خطأ غير متوقع', 'error');
});
