// RecipeHub main JS
document.addEventListener('DOMContentLoaded', function() {
    // Auto-submit filter form on select change
    document.querySelectorAll('.filter-select').forEach(sel => {
        sel.addEventListener('change', () => sel.closest('form').submit());
    });
});
