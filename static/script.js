// Wait for the DOM to load fully
document.addEventListener('DOMContentLoaded', () => {
    // Find all flash alert boxes
    const flashes = document.querySelectorAll('.flash');
    
    flashes.forEach(flash => {
        // After 3.5 seconds, smoothly transition them out
        setTimeout(() => {
            flash.style.transition = 'opacity 0.5s ease';
            flash.style.opacity = '0';
            // Completely remove from the page layout after transition finishes
            setTimeout(() => flash.remove(), 500);
        }, 3500);
    });
});