from django.shortcuts import redirect


class RoleBasedAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        public_urls = [
            '/', '/login/', '/register/', '/register/patient/',
            '/register/doctor/', '/logout/', '/admin/', '/static/', '/media/'
        ]
        current_path = request.path
        is_public = any(current_path.startswith(url) for url in public_urls)

        if request.user.is_authenticated and not is_public:
            user_role = request.user.role
            doctor_urls = ['/all-scans/', '/scan-detail/', '/report/']
            admin_urls = ['/admin/users/', '/admin/doctors/']

            if user_role == 'patient':
                if any(current_path.startswith(url) for url in doctor_urls + admin_urls):
                    return redirect('patient_dashboard')
            elif user_role == 'doctor':
                if any(current_path.startswith(url) for url in admin_urls):
                    return redirect('doctor_dashboard')

        response = self.get_response(request)
        return response