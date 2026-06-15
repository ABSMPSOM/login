
        function switchForm(formType) {
            const loginForm = document.getElementById('loginForm');
            const signupForm = document.getElementById('signupForm');
            const loginTab = document.getElementById('loginTab');
            const signupTab = document.getElementById('signupTab');

            if (formType === 'login') {
                // Show Login, Hide Signup
                loginForm.classList.remove('hidden-form');
                loginForm.classList.add('active-form');
                signupForm.classList.remove('active-form');
                signupForm.classList.add('hidden-form');
                
                // Update Tab Styles
                loginTab.classList.add('bg-white', 'shadow', 'text-blue-600');
                loginTab.classList.remove('text-gray-500');
                signupTab.classList.remove('bg-white', 'shadow', 'text-blue-600');
                signupTab.classList.add('text-gray-500');
            } else {
                // Show Signup, Hide Login
                signupForm.classList.remove('hidden-form');
                signupForm.classList.add('active-form');
                loginForm.classList.remove('active-form');
                loginForm.classList.add('hidden-form');
                
                // Update Tab Styles
                signupTab.classList.add('bg-white', 'shadow', 'text-blue-600');
                signupTab.classList.remove('text-gray-500');
                loginTab.classList.remove('bg-white', 'shadow', 'text-blue-600');
                loginTab.classList.add('text-gray-500');
            }
        }
