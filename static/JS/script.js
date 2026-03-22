$(document).ready(function() {
    // Dynamic route description
    $('#route').change(function() {
        const selected = $(this).find(':selected').data('desc');
        $('#route-desc').text(selected || 'Select a route to see details');
    });

    // Form validation with jQuery
    $('#applyForm').submit(function(e) {
        let valid = true;

        if ($('#name').val().trim() === '') {
            alert('Please enter your full name');
            valid = false;
        }
        if ($('#roll_no').val().trim() === '') {
            alert('Roll number is required');
            valid = false;
        }
        const email = $('#email').val().trim();
        if (!email.includes('@') || !email.includes('.')) {
            alert('Please enter a valid email address');
            valid = false;
        }
        if ($('#mobile').val().trim().length !== 10) {
            alert('Mobile number must be 10 digits');
            valid = false;
        }
        if ($('#route').val() === '') {
            alert('Please select a route');
            valid = false;
        }

        if (!valid) {
            e.preventDefault();
        } else {
            // Nice confirmation effect
            $('#submitBtn').html('<span class="spinner-border spinner-border-sm"></span> Submitting...');
        }
    });
});