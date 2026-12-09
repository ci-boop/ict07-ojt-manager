document.addEventListener('DOMContentLoaded', () => {
    const csrfToken = document.querySelector('meta[name="csrf-token"]')?.getAttribute('content') || '';

    const progressBar = document.getElementById('ojtProgressBar');
    if (progressBar) {
        progressBar.style.width = `${progressBar.dataset.progress || 0}%`;
    }

    function showToast(message, isError = false) {
        const toastEl = document.getElementById('liveToast');
        const msgEl = document.getElementById('liveToastMessage');
        if (!toastEl || !msgEl) return;

        toastEl.classList.remove('text-bg-primary', 'text-bg-danger', 'text-bg-success');
        toastEl.classList.add(isError ? 'text-bg-danger' : 'text-bg-success');
        msgEl.textContent = message;
        bootstrap.Toast.getOrCreateInstance(toastEl).show();
    }

    async function apiFetch(url, options = {}) {
        const headers = options.headers || {};
        if (options.method && options.method !== 'GET') {
            headers['X-CSRFToken'] = csrfToken;
        }
        const response = await fetch(url, { ...options, headers });
        const data = await response.json();
        if (!response.ok) {
            throw new Error(data.error || `Request failed (${response.status})`);
        }
        return data;
    }

    function buildStudentLogRow(log) {
        const tr = document.createElement('tr');
        tr.id = `log-row-${log.id}`;

        const tdDate = document.createElement('td');
        tdDate.className = 'text-nowrap';
        tdDate.textContent = log.log_date;

        const tdTime = document.createElement('td');
        tdTime.className = 'text-nowrap small';
        tdTime.textContent = `${log.time_in} - ${log.time_out}`;

        const tdHours = document.createElement('td');
        tdHours.className = 'fw-semibold';
        tdHours.textContent = log.rendered_hours;

        const tdTask = document.createElement('td');
        const taskDiv = document.createElement('div');
        taskDiv.textContent = log.task_description;
        tdTask.appendChild(taskDiv);

        if (log.mentor_remarks) {
            const remarkDiv = document.createElement('div');
            remarkDiv.className = 'small text-muted bg-light border-start border-2 border-primary ps-2 py-1 mt-1 rounded-end';
            const prefix = document.createElement('span');
            prefix.className = 'fw-semibold text-dark';
            prefix.textContent = 'Mentor: ';
            remarkDiv.append(prefix, log.mentor_remarks);
            tdTask.appendChild(remarkDiv);
        }

        const tdStatus = document.createElement('td');
        const badge = document.createElement('span');
        if (log.status === 'APPROVED') {
            badge.className = 'badge bg-success';
        } else if (log.status === 'REJECTED') {
            badge.className = 'badge bg-danger';
        } else {
            badge.className = 'badge bg-warning text-dark';
        }
        badge.textContent = log.status;
        tdStatus.appendChild(badge);

        const tdAction = document.createElement('td');
        tdAction.className = 'text-end';
        if (log.status === 'PENDING') {
            const delBtn = document.createElement('button');
            delBtn.className = 'btn btn-outline-danger btn-sm btn-delete-log';
            delBtn.dataset.logId = log.id;
            delBtn.textContent = 'Delete';
            tdAction.appendChild(delBtn);
        } else {
            const lockedBadge = document.createElement('span');
            lockedBadge.className = 'badge bg-light text-muted border fw-normal';
            lockedBadge.textContent = 'Locked';
            tdAction.appendChild(lockedBadge);
        }

        tr.append(tdDate, tdTime, tdHours, tdTask, tdStatus, tdAction);
        return tr;
    }

    // 1. Student Clock-In / Clock-Out Toggle
    const clockBtn = document.getElementById('clockToggleBtn');
    if (clockBtn) {
        clockBtn.addEventListener('click', async () => {
            clockBtn.disabled = true;
            try {
                const data = await apiFetch('/api/student/clock/', { method: 'POST' });
                showToast(data.message);
                const tbody = document.getElementById('studentLogsTableBody');
                document.getElementById('emptyLogsRow')?.remove();

                if (data.action === 'CLOCK_IN') {
                    clockBtn.textContent = 'Clock Out Now';
                    clockBtn.classList.replace('btn-success', 'btn-danger');
                    tbody?.prepend(buildStudentLogRow(data.log));
                } else {
                    clockBtn.textContent = 'Clock In Now';
                    clockBtn.classList.replace('btn-danger', 'btn-success');
                    const existingRow = document.getElementById(`log-row-${data.log.id}`);
                    if (existingRow) {
                        existingRow.replaceWith(buildStudentLogRow(data.log));
                    }
                }
                renderAnalyticsChart();
            } catch (err) {
                showToast(err.message, true);
            } finally {
                clockBtn.disabled = false;
            }
        });
    }

    // 2. Student Create Daily Log Modal (Dual-Layer Validation)
    const createLogForm = document.getElementById('createLogForm');
    if (createLogForm) {
        createLogForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            if (!createLogForm.checkValidity()) {
                createLogForm.classList.add('was-validated');
                return;
            }

            const payload = {
                log_date: document.getElementById('logDateInput').value,
                time_in: document.getElementById('timeInInput').value,
                time_out: document.getElementById('timeOutInput').value,
                task_description: document.getElementById('taskDescInput').value.trim(),
            };

            try {
                const data = await apiFetch('/api/student/logs/', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload),
                });
                document.getElementById('emptyLogsRow')?.remove();
                document.getElementById('studentLogsTableBody')?.prepend(buildStudentLogRow(data.log));
                createLogForm.reset();
                createLogForm.classList.remove('was-validated');
                bootstrap.Modal.getInstance(document.getElementById('addLogModal'))?.hide();
                showToast(data.message);
                renderAnalyticsChart();
            } catch (err) {
                showToast(err.message, true);
            }
        });
    }

    // 3. Student Inline Pending Log Deletion
    const studentLogsBody = document.getElementById('studentLogsTableBody');
    if (studentLogsBody) {
        studentLogsBody.addEventListener('click', async (e) => {
            const btn = e.target.closest('.btn-delete-log');
            if (!btn) return;
            const logId = btn.dataset.logId;
            try {
                const data = await apiFetch(`/api/student/logs/${logId}/`, { method: 'DELETE' });
                document.getElementById(`log-row-${logId}`)?.remove();
                showToast(data.message);
            } catch (err) {
                showToast(err.message, true);
            }
        });
    }

    // 4. Student Weekly PDF Report Upload
    const weeklyReportForm = document.getElementById('weeklyReportForm');
    if (weeklyReportForm) {
        weeklyReportForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const fileInput = document.getElementById('pdfFileInput');
            const file = fileInput.files[0];

            if (!weeklyReportForm.checkValidity() || !file || file.size > 5 * 1024 * 1024) {
                weeklyReportForm.classList.add('was-validated');
                if (file && file.size > 5 * 1024 * 1024) {
                    showToast('PDF must be 5 MB or smaller.', true);
                }
                return;
            }

            const formData = new FormData(weeklyReportForm);
            try {
                const data = await apiFetch('/api/student/reports/upload/', {
                    method: 'POST',
                    body: formData,
                });
                const list = document.getElementById('weeklyReportsList');
                document.getElementById('emptyReportsItem')?.remove();
                document.getElementById(`report-item-${data.report.week_number}`)?.remove();

                const li = document.createElement('li');
                li.className = 'list-group-item d-flex justify-content-between align-items-start gap-2';
                li.id = `report-item-${data.report.week_number}`;

                const leftDiv = document.createElement('div');
                const link = document.createElement('a');
                link.href = data.report.file_url;
                link.target = '_blank';
                link.className = 'fw-semibold text-decoration-none';
                link.textContent = `Week ${data.report.week_number} Report (PDF)`;

                const sub = document.createElement('div');
                sub.className = 'small text-muted';
                sub.textContent = `Uploaded ${data.report.uploaded_at}`;

                leftDiv.append(link, sub);

                const badge = document.createElement('span');
                badge.className = 'badge bg-secondary';
                badge.textContent = data.report.milestone_grade;

                li.append(leftDiv, badge);
                list?.appendChild(li);

                weeklyReportForm.reset();
                weeklyReportForm.classList.remove('was-validated');
                showToast(data.message);
            } catch (err) {
                showToast(err.message, true);
            }
        });
    }

    // 5. Mentor Risk Filter Dropdown
    const riskSelect = document.getElementById('riskFilterSelect');
    if (riskSelect) {
        riskSelect.addEventListener('change', async () => {
            try {
                const data = await apiFetch(`/api/mentor/trainees/?risk=${encodeURIComponent(riskSelect.value)}`);
                const tbody = document.getElementById('mentorTraineesTableBody');
                if (!tbody) return;
                tbody.replaceChildren();

                if (data.trainees.length === 0) {
                    const emptyTr = document.createElement('tr');
                    const emptyTd = document.createElement('td');
                    emptyTd.colSpan = 4;
                    emptyTd.className = 'text-center text-muted py-4';
                    emptyTd.textContent = 'No trainees match this risk status.';
                    emptyTr.appendChild(emptyTd);
                    tbody.appendChild(emptyTr);
                    return;
                }

                data.trainees.forEach((t) => {
                    const tr = document.createElement('tr');

                    const tdName = document.createElement('td');
                    const nameDiv = document.createElement('div');
                    nameDiv.className = 'fw-semibold';
                    nameDiv.textContent = t.full_name;
                    const idDiv = document.createElement('div');
                    idDiv.className = 'small text-muted';
                    idDiv.textContent = t.student_id;
                    tdName.append(nameDiv, idDiv);

                    const tdComp = document.createElement('td');
                    tdComp.className = 'small';
                    tdComp.textContent = `${t.company} (${t.department})`;

                    const pct = Math.min(Math.max(Number(t.percentage || 0), 0), 100);
                    const colorClass = t.risk_code === 'completed' ? 'bg-success' : t.risk_code === 'behind' ? 'bg-danger' : 'bg-primary';

                    const tdHours = document.createElement('td');
                    tdHours.style.minWidth = '165px';

                    const labelRow = document.createElement('div');
                    labelRow.className = 'd-flex justify-content-between small fw-semibold mb-1';

                    const hoursSpan = document.createElement('span');
                    hoursSpan.textContent = `${t.approved_hours.toFixed(2)} / ${t.required_hours.toFixed(2)} hrs`;

                    const pctSpan = document.createElement('span');
                    pctSpan.className = 'text-muted';
                    pctSpan.textContent = `${pct}%`;

                    labelRow.append(hoursSpan, pctSpan);

                    const progressWrap = document.createElement('div');
                    progressWrap.className = 'progress';
                    progressWrap.style.height = '6px';

                    const bar = document.createElement('div');
                    bar.className = `progress-bar ${colorClass}`;
                    bar.role = 'progressbar';
                    bar.style.width = `${pct}%`;
                    bar.setAttribute('aria-valuenow', String(pct));
                    bar.setAttribute('aria-valuemin', '0');
                    bar.setAttribute('aria-valuemax', '100');

                    progressWrap.appendChild(bar);
                    tdHours.append(labelRow, progressWrap);

                    const tdBadge = document.createElement('td');
                    const badge = document.createElement('span');
                    badge.className = `badge ${colorClass}`;
                    badge.textContent = t.risk_label;
                    tdBadge.appendChild(badge);

                    tr.append(tdName, tdComp, tdHours, tdBadge);
                    tbody.appendChild(tr);
                });
            } catch (err) {
                showToast(err.message, true);
            }
        });
    }

    // 6. Mentor Inline Daily Log Approval / Rejection
    const pendingLogsBody = document.getElementById('pendingLogsTableBody');
    if (pendingLogsBody) {
        pendingLogsBody.addEventListener('click', async (e) => {
            const btn = e.target.closest('.btn-review-log');
            if (!btn) return;
            const logId = btn.dataset.logId;
            const decision = btn.dataset.decision;
            const row = document.getElementById(`mentor-log-row-${logId}`);
            const remarks = row?.querySelector('.log-remarks-input')?.value || '';

            try {
                const data = await apiFetch(`/api/mentor/logs/${logId}/review/`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ status: decision, remarks }),
                });
                row?.remove();
                const remainingRows = pendingLogsBody.querySelectorAll('tr[id^="mentor-log-row-"]').length;
                if (remainingRows === 0) {
                    pendingLogsBody.replaceChildren();
                    const emptyTr = document.createElement('tr');
                    emptyTr.id = 'noPendingLogsRow';
                    const emptyTd = document.createElement('td');
                    emptyTd.colSpan = 6;
                    emptyTd.className = 'text-center text-muted py-4';
                    emptyTd.textContent = 'All submitted daily logs have been reviewed.';
                    emptyTr.appendChild(emptyTd);
                    pendingLogsBody.appendChild(emptyTr);
                }
                showToast(data.message);
                renderAnalyticsChart();
            } catch (err) {
                showToast(err.message, true);
            }
        });
    }

    // 7. Mentor Weekly Report Milestone Grading Modal
    document.querySelectorAll('.btn-open-grade').forEach((btn) => {
        btn.addEventListener('click', () => {
            document.getElementById('gradeReportIdInput').value = btn.dataset.reportId;
            document.getElementById('gradeReportModalLabel').textContent = `Grade Week ${btn.dataset.week} Report`;
            document.getElementById('milestoneGradeInput').value = btn.dataset.grade || '';
            document.getElementById('milestoneFeedbackInput').value = btn.dataset.feedback || '';
        });
    });

    const gradeForm = document.getElementById('gradeReportForm');
    if (gradeForm) {
        gradeForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            if (!gradeForm.checkValidity()) {
                gradeForm.classList.add('was-validated');
                return;
            }
            const reportId = document.getElementById('gradeReportIdInput').value;
            const grade = document.getElementById('milestoneGradeInput').value;
            const feedback = document.getElementById('milestoneFeedbackInput').value.trim();

            try {
                const data = await apiFetch(`/api/mentor/reports/${reportId}/grade/`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ grade, feedback }),
                });
                const cell = document.getElementById(`report-grade-badge-${reportId}`);
                if (cell) {
                    const badge = document.createElement('span');
                    badge.className = 'badge bg-success';
                    badge.textContent = `${data.milestone_grade}%`;
                    cell.replaceChildren(badge);
                }
                const openBtn = document.querySelector(`.btn-open-grade[data-report-id="${reportId}"]`);
                if (openBtn) {
                    openBtn.dataset.grade = data.milestone_grade;
                    openBtn.dataset.feedback = feedback;
                    openBtn.textContent = 'Edit Grade';
                    openBtn.classList.replace('btn-primary', 'btn-outline-primary');
                }
                gradeForm.classList.remove('was-validated');
                bootstrap.Modal.getInstance(document.getElementById('gradeReportModal'))?.hide();
                showToast(data.message);
            } catch (err) {
                showToast(err.message, true);
            }
        });
    }

    // 8. Dynamic Chart.js Hours Analytics
    let hoursChartInstance = null;
    async function renderAnalyticsChart() {
        const canvas = document.getElementById('hoursAnalyticsChart');
        if (!canvas || typeof Chart === 'undefined') return;

        try {
            const data = await apiFetch('/api/analytics/hours/');
            if (hoursChartInstance) {
                hoursChartInstance.destroy();
            }
            const isSingleTrainee = Array.isArray(data.labels) && data.labels.length === 1;
            hoursChartInstance = new Chart(canvas, {
                type: 'bar',
                data: {
                    labels: data.labels,
                    datasets: [
                        {
                            label: 'Approved Hours',
                            data: data.approved,
                            backgroundColor: '#198754',
                            maxBarThickness: 56,
                        },
                        {
                            label: 'Remaining Hours',
                            data: data.remaining,
                            backgroundColor: '#cbd5e1',
                            maxBarThickness: 56,
                        },
                    ],
                },
                options: {
                    indexAxis: isSingleTrainee ? 'y' : 'x',
                    responsive: true,
                    maintainAspectRatio: false,
                    scales: {
                        x: { stacked: true, beginAtZero: true },
                        y: { stacked: true, beginAtZero: true },
                    },
                },
            });
        } catch (err) {
            console.error('Chart load failed:', err);
        }
    }

    renderAnalyticsChart();
});