import csv
import io
import json
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from django.contrib.auth import authenticate, login, logout
from django.db.models import DecimalField, Q, Sum, Value
from django.db.models.functions import Coalesce
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_GET, require_http_methods, require_POST
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from .models import DailyLog, InternProfile, SecurityAuditLog, User, WeeklyReport


def home_redirect(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.user.role == User.Role.MENTOR:
        return redirect('mentor_dashboard')
    return redirect('student_dashboard')


@require_http_methods(['GET', 'POST'])
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    error_message = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        error_message = 'Invalid username or password.'

    return render(request, 'login.html', {'error_message': error_message})


@require_POST
def logout_view(request):
    logout(request)
    return redirect('login')


# ==============================================================================
# ROLE 1: STUDENT TRAINEE DASHBOARD & ASYNC APIs
# ==============================================================================

@require_GET
def student_dashboard(request):
    profile = get_object_or_404(InternProfile, user=request.user)
    logs = DailyLog.objects.filter(intern=profile)
    reports = WeeklyReport.objects.filter(intern=profile)
    open_shift = logs.filter(log_date=timezone.localdate(), time_out__isnull=True).first()

    approved_sum = logs.filter(status=DailyLog.Status.APPROVED).aggregate(
        total=Coalesce(Sum('rendered_hours'), Value(Decimal('0.00')), output_field=DecimalField())
    )['total']

    pending_sum = logs.filter(status=DailyLog.Status.PENDING).aggregate(
        total=Coalesce(Sum('rendered_hours'), Value(Decimal('0.00')), output_field=DecimalField())
    )['total']

    completion_pct = min(round((approved_sum / profile.required_hours) * 100, 1), 100.0) if profile.required_hours > 0 else 0

    context = {
        'profile': profile,
        'logs': logs,
        'reports': reports,
        'open_shift': open_shift,
        'approved_hours': approved_sum,
        'pending_hours': pending_sum,
        'completion_pct': completion_pct,
    }
    return render(request, 'student_dashboard.html', context)


@require_POST
def api_student_clock(request):
    profile = get_object_or_404(InternProfile, user=request.user)
    today = timezone.localdate()
    now_time = timezone.localtime().time().replace(microsecond=0)

    open_log = DailyLog.objects.filter(
        intern=profile,
        log_date=today,
        time_out__isnull=True,
    ).first()

    if open_log:
        dt_in = datetime.combine(today, open_log.time_in)
        dt_out = datetime.combine(today, now_time)
        elapsed_hours = max((dt_out - dt_in).total_seconds() / 3600, 0.01)

        open_log.time_out = now_time
        open_log.rendered_hours = Decimal(str(round(elapsed_hours, 2)))
        open_log.save(update_fields=['time_out', 'rendered_hours'])

        return JsonResponse({
            'action': 'CLOCK_OUT',
            'message': f'Clocked out at {now_time.strftime("%I:%M %p")} ({open_log.rendered_hours} hrs recorded).',
            'log': _serialize_log(open_log),
        })

    new_log = DailyLog.objects.create(
        intern=profile,
        log_date=today,
        time_in=now_time,
        task_description='Shift in progress — submit or edit daily task details.',
        status=DailyLog.Status.PENDING,
    )
    return JsonResponse({
        'action': 'CLOCK_IN',
        'message': f'Clocked in at {now_time.strftime("%I:%M %p")}.',
        'log': _serialize_log(new_log),
    }, status=201)


@require_POST
def api_student_create_log(request):
    profile = get_object_or_404(InternProfile, user=request.user)
    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'error': 'Invalid JSON payload.'}, status=400)

    log_date_str = payload.get('log_date', '').strip()
    time_in_str = payload.get('time_in', '').strip()
    time_out_str = payload.get('time_out', '').strip()
    task_description = payload.get('task_description', '').strip()

    if not all([log_date_str, time_in_str, time_out_str, task_description]):
        return JsonResponse({'error': 'All fields are required.'}, status=400)

    if len(task_description) < 10:
        return JsonResponse({'error': 'Task description must be at least 10 characters.'}, status=400)

    try:
        parsed_date = date.fromisoformat(log_date_str)
        parsed_in = datetime.strptime(time_in_str, '%H:%M').time()
        parsed_out = datetime.strptime(time_out_str, '%H:%M').time()
    except ValueError:
        return JsonResponse({'error': 'Invalid date or time format.'}, status=400)

    if parsed_out <= parsed_in:
        return JsonResponse({'error': 'Time out must be later than time in.'}, status=400)

    hours_float = (datetime.combine(parsed_date, parsed_out) - datetime.combine(parsed_date, parsed_in)).total_seconds() / 3600
    if hours_float > 16:
        return JsonResponse({'error': 'Single daily log cannot exceed 16 hours.'}, status=400)

    log = DailyLog.objects.create(
        intern=profile,
        log_date=parsed_date,
        time_in=parsed_in,
        time_out=parsed_out,
        rendered_hours=Decimal(str(round(hours_float, 2))),
        task_description=task_description,
        status=DailyLog.Status.PENDING,
    )
    return JsonResponse({
        'message': 'Daily task log submitted for mentor review.',
        'log': _serialize_log(log),
    }, status=201)


@require_http_methods(['DELETE'])
def api_student_delete_log(request, log_id):
    profile = get_object_or_404(InternProfile, user=request.user)
    log = get_object_or_404(DailyLog, id=log_id, intern=profile)

    if log.status != DailyLog.Status.PENDING:
        return JsonResponse({'error': 'Only pending logs can be deleted.'}, status=400)

    log.delete()
    return JsonResponse({'message': 'Pending log deleted.'})


@require_POST
def api_student_upload_report(request):
    profile = get_object_or_404(InternProfile, user=request.user)
    week_raw = request.POST.get('week_number', '').strip()
    pdf_file = request.FILES.get('pdf_file')

    if not week_raw.isdigit() or int(week_raw) < 1 or int(week_raw) > 52:
        return JsonResponse({'error': 'Week number must be between 1 and 52.'}, status=400)

    if not pdf_file:
        return JsonResponse({'error': 'Please attach a PDF report file.'}, status=400)

    max_bytes = 5 * 1024 * 1024  # 5 MB limit
    if pdf_file.size > max_bytes:
        return JsonResponse({'error': 'PDF file exceeds the 5 MB maximum size limit.'}, status=400)

    if pdf_file.content_type != 'application/pdf' or not pdf_file.name.lower().endswith('.pdf'):
        return JsonResponse({'error': 'Invalid file type. Only PDF documents are allowed.'}, status=400)

    header = pdf_file.read(5)
    pdf_file.seek(0)
    if header != b'%PDF-':
        return JsonResponse({'error': 'File signature check failed. Corrupted or spoofed PDF.'}, status=400)

    report, created = WeeklyReport.objects.update_or_create(
        intern=profile,
        week_number=int(week_raw),
        defaults={'pdf_file': pdf_file},
    )

    return JsonResponse({
        'message': f'Week {report.week_number} PDF report {"uploaded" if created else "updated"} successfully.',
        'report': {
            'id': report.id,
            'week_number': report.week_number,
            'file_url': report.pdf_file.url,
            'uploaded_at': timezone.localtime(report.uploaded_at).strftime('%Y-%m-%d %H:%M'),
            'milestone_grade': str(report.milestone_grade) if report.milestone_grade is not None else 'Ungraded',
        },
    }, status=201)


# ==============================================================================
# ROLE 2: FACULTY ADVISOR / INDUSTRY MENTOR DASHBOARD & ASYNC APIs
# ==============================================================================

@require_GET
def mentor_dashboard(request):
    interns = _annotate_intern_progress(
        InternProfile.objects.select_related('user').filter(mentor=request.user)
    )
    pending_logs = DailyLog.objects.select_related('intern__user').filter(
        intern__mentor=request.user,
        status=DailyLog.Status.PENDING,
    )
    reports = WeeklyReport.objects.select_related('intern__user').filter(
        intern__mentor=request.user
    )
    audit_logs = SecurityAuditLog.objects.select_related('user')[:10]

    context = {
        'interns': interns,
        'pending_logs': pending_logs,
        'reports': reports,
        'audit_logs': audit_logs,
    }
    return render(request, 'mentor_dashboard.html', context)


@require_GET
def api_mentor_trainees(request):
    risk_filter = request.GET.get('risk', 'all').lower()
    interns = _annotate_intern_progress(
        InternProfile.objects.select_related('user').filter(mentor=request.user)
    )

    results = []
    for intern in interns:
        pct = float(round((intern.approved_hours / intern.required_hours) * 100, 1)) if intern.required_hours > 0 else 0.0
        if pct >= 100.0:
            risk_code, risk_label = 'completed', 'Completed'
        elif pct < 50.0:
            risk_code, risk_label = 'behind', 'Behind'
        else:
            risk_code, risk_label = 'on_track', 'On Track'

        if risk_filter != 'all' and risk_code != risk_filter:
            continue

        results.append({
            'id': intern.id,
            'student_id': intern.student_id_number,
            'full_name': intern.user.get_full_name() or intern.user.username,
            'company': intern.company_name,
            'department': intern.department,
            'approved_hours': float(intern.approved_hours),
            'required_hours': float(intern.required_hours),
            'percentage': min(pct, 100.0),
            'risk_code': risk_code,
            'risk_label': risk_label,
        })

    return JsonResponse({'trainees': results})


@require_POST
def api_mentor_review_log(request, log_id):
    log = get_object_or_404(DailyLog, id=log_id, intern__mentor=request.user)
    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'error': 'Invalid JSON payload.'}, status=400)

    decision = payload.get('status', '').upper()
    remarks = payload.get('remarks', '').strip()[:255]

    if decision not in {DailyLog.Status.APPROVED, DailyLog.Status.REJECTED}:
        return JsonResponse({'error': 'Status must be APPROVED or REJECTED.'}, status=400)

    log.status = decision
    log.mentor_remarks = remarks
    log.save(update_fields=['status', 'mentor_remarks'])

    return JsonResponse({
        'message': f'Log marked as {decision}.',
        'log_id': log.id,
        'status': log.status,
        'remarks': log.mentor_remarks,
    })


@require_POST
def api_mentor_grade_report(request, report_id):
    report = get_object_or_404(WeeklyReport, id=report_id, intern__mentor=request.user)
    try:
        payload = json.loads(request.body.decode('utf-8'))
        grade = Decimal(str(payload.get('grade', '')))
    except (json.JSONDecodeError, UnicodeDecodeError, InvalidOperation):
        return JsonResponse({'error': 'Provide a valid numeric grade.'}, status=400)

    if grade < Decimal('0') or grade > Decimal('100'):
        return JsonResponse({'error': 'Grade must be between 0 and 100.'}, status=400)

    report.milestone_grade = round(grade, 2)
    report.feedback = str(payload.get('feedback', '')).strip()
    report.save(update_fields=['milestone_grade', 'feedback'])

    return JsonResponse({
        'message': f'Week {report.week_number} graded ({report.milestone_grade}%).',
        'report_id': report.id,
        'milestone_grade': str(report.milestone_grade),
    })


# ==============================================================================
# SHARED ANALYTICS (CHART.JS) & HONORS CSV/PDF REPORTING ENGINE (+5 PTS)
# ==============================================================================

@require_GET
def api_analytics_hours(request):
    if request.user.role == User.Role.MENTOR:
        interns = _annotate_intern_progress(
            InternProfile.objects.select_related('user').filter(mentor=request.user)
        )
    else:
        interns = _annotate_intern_progress(
            InternProfile.objects.select_related('user').filter(user=request.user)
        )

    labels, approved, remaining = [], [], []
    for intern in interns:
        labels.append(intern.user.get_full_name() or intern.user.username)
        app_val = float(intern.approved_hours)
        req_val = float(intern.required_hours)
        approved.append(app_val)
        remaining.append(max(round(req_val - app_val, 2), 0.0))

    return JsonResponse({
        'labels': labels,
        'approved': approved,
        'remaining': remaining,
    })


@require_GET
def export_dtr_csv(request):
    logs = _get_exportable_logs(request)
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="ojt_verified_dtr.csv"'

    writer = csv.writer(response)
    writer.writerow(['Student ID', 'Trainee Name', 'Company', 'Date', 'Time In', 'Time Out', 'Rendered Hours', 'Task Description', 'Status'])
    for log in logs:
        writer.writerow([
            log.intern.student_id_number,
            log.intern.user.get_full_name() or log.intern.user.username,
            log.intern.company_name,
            log.log_date.isoformat(),
            log.time_in.strftime('%H:%M'),
            log.time_out.strftime('%H:%M') if log.time_out else 'Active',
            f'{log.rendered_hours:.2f}',
            log.task_description,
            log.status,
        ])
    return response


@require_GET
def export_dtr_pdf(request):
    logs = _get_exportable_logs(request)
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    y = height - 50
    pdf.setFont('Helvetica-Bold', 15)
    pdf.drawString(50, y, 'ICT 07 OJT Manager — Verified Daily Time Record (DTR) Summary')
    y -= 20
    pdf.setFont('Helvetica', 10)
    pdf.drawString(50, y, f'Generated by: {request.user.get_full_name() or request.user.username} | Date: {timezone.localdate().isoformat()}')
    y -= 25

    pdf.setFont('Helvetica-Bold', 9)
    pdf.drawString(50, y, 'Date')
    pdf.drawString(120, y, 'Trainee')
    pdf.drawString(245, y, 'In / Out')
    pdf.drawString(330, y, 'Hours')
    pdf.drawString(380, y, 'Task Summary')
    y -= 8
    pdf.line(50, y, width - 50, y)
    y -= 15

    pdf.setFont('Helvetica', 9)
    total_hours = Decimal('0.00')

    for log in logs:
        if y < 60:
            pdf.showPage()
            y = height - 50
            pdf.setFont('Helvetica', 9)

        time_span = f"{log.time_in.strftime('%H:%M')}-{log.time_out.strftime('%H:%M') if log.time_out else 'OPEN'}"
        trainee_name = (log.intern.user.get_full_name() or log.intern.user.username)[:20]
        task_short = (log.task_description[:42] + '...') if len(log.task_description) > 45 else log.task_description

        pdf.drawString(50, y, log.log_date.isoformat())
        pdf.drawString(120, y, trainee_name)
        pdf.drawString(245, y, time_span)
        pdf.drawString(330, y, f'{log.rendered_hours:.2f}')
        pdf.drawString(380, y, task_short)
        total_hours += log.rendered_hours
        y -= 16

    y -= 10
    pdf.line(50, y, width - 50, y)
    y -= 18
    pdf.setFont('Helvetica-Bold', 10)
    pdf.drawString(50, y, f'Total Approved Rendered Hours: {total_hours:.2f} hrs')

    pdf.save()
    buffer.seek(0)
    response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="ojt_verified_dtr_report.pdf"'
    return response


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================

def _annotate_intern_progress(queryset):
    return queryset.annotate(
        approved_hours=Coalesce(
            Sum('daily_logs__rendered_hours', filter=Q(daily_logs__status=DailyLog.Status.APPROVED)),
            Value(Decimal('0.00')),
            output_field=DecimalField(),
        )
    )


def _get_exportable_logs(request):
    base_qs = DailyLog.objects.select_related('intern__user').filter(status=DailyLog.Status.APPROVED)
    if request.user.role == User.Role.MENTOR:
        intern_id = request.GET.get('intern_id')
        qs = base_qs.filter(intern__mentor=request.user)
        if intern_id and intern_id.isdigit():
            qs = qs.filter(intern_id=int(intern_id))
        return qs
    return base_qs.filter(intern__user=request.user)


def _serialize_log(log):
    return {
        'id': log.id,
        'log_date': log.log_date.isoformat(),
        'time_in': log.time_in.strftime('%I:%M %p'),
        'time_out': log.time_out.strftime('%I:%M %p') if log.time_out else 'In Progress',
        'rendered_hours': f'{log.rendered_hours:.2f}',
        'task_description': log.task_description,
        'status': log.status,
        'mentor_remarks': log.mentor_remarks,
    }