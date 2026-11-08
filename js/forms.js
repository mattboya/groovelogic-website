/*
  File: js/forms.js
  Description: Submits the contact and feedback forms to Formspree without leaving the page.
  Feedback forms carry a data-app attribute so each message says which app it is about.
  Android waitlist forms also carry data-form="waitlist".
*/

document.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('form.contact-form').forEach(function(form) {

        // Status line under the submit button, announced to screen readers.
        const status = document.createElement('p');
        status.className = 'form-status';
        status.setAttribute('role', 'status');
        form.appendChild(status);

        const button = form.querySelector('button[type="submit"]');

        form.addEventListener('submit', function(event) {
            event.preventDefault();

            const formData = new FormData(form);
            const appName = form.dataset.app;
            const messageType = (formData.get('type') || '').toUpperCase();
            const emailAddress = formData.get('email');

            // Formspree uses the `_subject` field for the email subject line.
            if (form.dataset.form === 'waitlist') {
                formData.append('_subject', `[${appName}] Android waitlist: ${emailAddress}`);
                formData.append('app', appName);
                formData.append('list', 'android-waitlist');
            } else if (appName) {
                formData.append('_subject', `[${appName}] [${messageType}] from ${emailAddress}`);
                formData.append('app', appName);
            } else if (formData.get('subject')) {
                formData.append('_subject', `[Groove Logic] ${formData.get('subject')}`);
            }

            button.disabled = true;
            status.className = 'form-status';
            status.textContent = 'Sending…';

            fetch(form.action, {
                method: 'POST',
                body: formData,
                headers: { 'Accept': 'application/json' }
            }).then(function(response) {
                if (response.ok) {
                    status.classList.add('success');
                    // A tiny cassette whose reels spin while the message "plays".
                    status.innerHTML =
                        '<svg class="cassette" viewBox="0 0 48 32" aria-hidden="true">' +
                        '<rect x="1.5" y="1.5" width="45" height="29" rx="4"/>' +
                        '<rect x="9" y="7.5" width="30" height="12" rx="6"/>' +
                        '<g class="reel"><circle cx="15" cy="13.5" r="3.5"/><path d="M15 10v7M11.5 13.5h7"/></g>' +
                        '<g class="reel"><circle cx="33" cy="13.5" r="3.5"/><path d="M33 10v7M29.5 13.5h7"/></g>' +
                        '<path d="M12 30.5l3-5h18l3 5"/></svg>';
                    const message = document.createElement('span');
                    message.textContent = form.dataset.form === 'waitlist'
                        ? "You're on the list. We'll email you if it comes to Android."
                        : 'Thanks! Your message has been sent.';
                    status.appendChild(message);
                    form.reset();
                } else {
                    status.classList.add('error');
                    status.textContent = 'Oops! There was a problem sending your message. Please try again later.';
                }
            }).catch(function(error) {
                console.error('Form submission error:', error);
                status.classList.add('error');
                status.textContent = 'Oops! There was a network error. Please try again later.';
            }).finally(function() {
                button.disabled = false;
            });
        });
    });
});
