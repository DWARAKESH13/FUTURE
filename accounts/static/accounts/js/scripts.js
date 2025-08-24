// scripts.js
$(function() {
    $('#id_date_of_birth').datepicker({
        dateFormat: 'yy-mm-dd',
        changeMonth: true,
        changeYear: true,
        yearRange: '1900:2025'  // You can adjust this range as needed
    });
});

function toggleInstructions(elementId) {
    var instructions = document.getElementById(elementId);
    if (instructions.style.display === 'none') {
        instructions.style.display = 'block';
    } else {
        instructions.style.display = 'none';
    }
}
