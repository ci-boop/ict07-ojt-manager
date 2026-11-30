from datetime import time, timedelta
from decimal import Decimal
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils import timezone
from app.models import DailyLog, InternProfile, User, WeeklyReport

MINIMAL_VALID_PDF = (
    b'%PDF-1.4\n'
    b'1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n'
    b'2 0 obj<</Type/Pages/Count 1/Kids[3 0 R]>>endobj\n'
    b'3 0 obj<</Type/Page/MediaBox[0 0 612 792]/Parent 2 0 R/Resources<<>>>>endobj\n'
    b'xref\n0 4\n0000000000 65535 f \n0000000009 00000 n \n0000000058 00000 n \n0000000115 00000 n \n'
    b'trailer<</Size 4/Root 1 0 R>>\nstartxref\n190\n%%EOF'
)


class Command(BaseCommand):
    help = 'Seeds sample mentors, trainees, daily logs, and weekly PDF reports for ICT 07.'

    def handle(self, *args, **options):
        mentor, created = User.objects.get_or_create(
            username='mentor1',
            defaults={
                'email': 'mentor1@university.edu.ph',
                'first_name': 'Prof. Ryan',
                'last_name': 'Gonzaga',
                'role': User.Role.MENTOR,
            },
        )
        if created:
            mentor.set_password('Mentor1234!')
            mentor.save()

        trainees_spec = [
            {
                'username': 'student1',
                'email': 'student1@university.edu.ph',
                'first_name': 'Cloyd Ian',
                'last_name': 'Villanueva',
                'student_id': '2023-00412',
                'company': 'VXI Global Solutions',
                'department': 'IT Infrastructure & Support',
                'approved_blocks': [Decimal('80.00'), Decimal('88.00')],  # 168 / 260 hrs (64.6% - On Track)
            },
            {
                'username': 'student2',
                'email': 'student2@university.edu.ph',
                'first_name': 'Charlotte',
                'last_name': 'Carmona',
                'student_id': '2023-00419',
                'company': 'VXI Global Solutions',
                'department': 'Systems Administration',
                'approved_blocks': [Decimal('40.00'), Decimal('32.00')],  # 72 / 260 hrs (27.7% - Behind)
            },
            {
                'username': 'student3',
                'email': 'student3@university.edu.ph',
                'first_name': 'Carmela',
                'last_name': 'Isabella',
                'student_id': '2023-00425',
                'company': 'Davao Tech Hub Inc.',
                'department': 'Web & Database Engineering',
                'approved_blocks': [Decimal('130.00'), Decimal('130.00')],  # 260 / 260 hrs (100% - Completed)
            },
        ]

        today = timezone.localdate()

        for idx, spec in enumerate(trainees_spec, start=1):
            user, u_created = User.objects.get_or_create(
                username=spec['username'],
                defaults={
                    'email': spec['email'],
                    'first_name': spec['first_name'],
                    'last_name': spec['last_name'],
                    'role': User.Role.STUDENT,
                },
            )
            if u_created:
                user.set_password('Student1234!')
                user.save()

            profile, p_created = InternProfile.objects.get_or_create(
                user=user,
                defaults={
                    'mentor': mentor,
                    'student_id_number': spec['student_id'],
                    'company_name': spec['company'],
                    'department': spec['department'],
                    'required_hours': Decimal('260.00'),
                    'start_date': today - timedelta(days=45),
                },
            )

            if p_created:
                for block_i, hrs in enumerate(spec['approved_blocks'], start=1):
                    DailyLog.objects.create(
                        intern=profile,
                        log_date=today - timedelta(days=(14 - block_i * 3)),
                        time_in=time(8, 0),
                        time_out=time(17, 0),
                        rendered_hours=hrs,
                        task_description=f'Sprint {block_i}: Workstation provisioning, network diagnostics, and ticket resolution.',
                        status=DailyLog.Status.APPROVED,
                        mentor_remarks='Verified against company DTR.',
                    )

                DailyLog.objects.create(
                    intern=profile,
                    log_date=today - timedelta(days=1),
                    time_in=time(8, 0),
                    time_out=time(17, 0),
                    rendered_hours=Decimal('8.00'),
                    task_description='Configured database backup scripts and updated internal asset inventory.',
                    status=DailyLog.Status.PENDING,
                )

                report = WeeklyReport(
                    intern=profile,
                    week_number=1,
                    milestone_grade=Decimal('94.50') if idx == 1 else None,
                    feedback='Well-structured weekly technical summary.' if idx == 1 else '',
                )
                report.pdf_file.save(f'{spec["username"]}_week1.pdf', ContentFile(MINIMAL_VALID_PDF), save=True)

        self.stdout.write(self.style.SUCCESS('Database seeded successfully with 1 Mentor and 3 Trainees.'))