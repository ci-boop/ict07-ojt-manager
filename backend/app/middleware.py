from django.core.cache import cache
from django.http import HttpResponseForbidden, JsonResponse
from django.shortcuts import redirect
from .models import SecurityAuditLog, User


class RBACMiddleware:
    PROTECTED_PREFIXES = ('/student/', '/mentor/', '/api/')

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path

        if any(path.startswith(prefix) for prefix in self.PROTECTED_PREFIXES):
            if not request.user.is_authenticated:
                if path.startswith('/api/'):
                    return JsonResponse({'error': 'Authentication required'}, status=401)
                return redirect('/login/')

            role = getattr(request.user, 'role', None)

            if (path.startswith('/student/') or path.startswith('/api/student/')) and role != User.Role.STUDENT:
                return HttpResponseForbidden('403 Forbidden: Student Trainee access only.')

            if (path.startswith('/mentor/') or path.startswith('/api/mentor/')) and role != User.Role.MENTOR:
                return HttpResponseForbidden('403 Forbidden: Faculty/Industry Mentor access only.')

        return self.get_response(request)


class RateLimitAndAuditMiddleware:
    RATE_LIMIT_MAX = 60  # requests per minute per IP
    AUDIT_METHODS = {'POST', 'PUT', 'PATCH', 'DELETE'}
    AUDIT_PREFIXES = ('/api/mentor/', '/api/reports/', '/student/reports/')

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        ip = self._get_client_ip(request)

        if request.path.startswith('/api/'):
            cache_key = f'rl:{ip}'
            count = cache.get(cache_key, 0)
            if count >= self.RATE_LIMIT_MAX:
                return JsonResponse(
                    {'error': 'Too many requests. Please slow down.'},
                    status=429,
                )
            cache.set(cache_key, count + 1, timeout=60)

        response = self.get_response(request)

        if (
            request.method in self.AUDIT_METHODS
            and any(request.path.startswith(p) for p in self.AUDIT_PREFIXES)
            and response.status_code < 400
        ):
            SecurityAuditLog.objects.create(
                user=request.user if request.user.is_authenticated else None,
                ip_address=ip,
                action=f'{request.method} {request.path} -> HTTP {response.status_code}',
                endpoint=request.path,
            )

        return response

    @staticmethod
    def _get_client_ip(request):
        forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if forwarded_for:
            return forwarded_for.split(',')[0].strip()
        return request.META.get('REMOTE_ADDR', '127.0.0.1')