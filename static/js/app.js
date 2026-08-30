// ============================================================
// AI Career Copilot — Client-Side JavaScript
// ============================================================

document.addEventListener('DOMContentLoaded', () => {
    initUploadTabs();
    initDragDrop();
    initFormLoading();
    initFlashAutoDismiss();
    initSkillBars();
});

// --- Skill Bar Widths (from data-width attribute) ---
function initSkillBars() {
    document.querySelectorAll('.skill-bar .fill[data-width]').forEach(el => {
        el.style.width = el.dataset.width + '%';
    });
}

// --- Upload Tab Switching ---
function initUploadTabs() {
    const tabs = document.querySelectorAll('.upload-tab');
    const contents = document.querySelectorAll('.tab-content');

    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            const target = tab.dataset.tab;

            tabs.forEach(t => t.classList.remove('active'));
            contents.forEach(c => c.classList.remove('active'));

            tab.classList.add('active');
            const targetEl = document.getElementById(`tab-${target}`);
            if (targetEl) targetEl.classList.add('active');
        });
    });
}

// --- Drag & Drop File Upload ---
function initDragDrop() {
    const dropArea = document.getElementById('drop-area');
    const fileInput = document.getElementById('resume-file');
    const fileNameDisplay = document.getElementById('file-name');

    if (!dropArea || !fileInput) return;

    // Click to open file dialog
    dropArea.addEventListener('click', () => fileInput.click());

    // Drag events
    ['dragenter', 'dragover'].forEach(evt => {
        dropArea.addEventListener(evt, (e) => {
            e.preventDefault();
            e.stopPropagation();
            dropArea.classList.add('drag-over');
        });
    });

    ['dragleave', 'drop'].forEach(evt => {
        dropArea.addEventListener(evt, (e) => {
            e.preventDefault();
            e.stopPropagation();
            dropArea.classList.remove('drag-over');
        });
    });

    dropArea.addEventListener('drop', (e) => {
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            fileInput.files = files;
            updateFileName(files[0]);
        }
    });

    fileInput.addEventListener('change', () => {
        if (fileInput.files.length > 0) {
            updateFileName(fileInput.files[0]);
        }
    });

    function updateFileName(file) {
        if (fileNameDisplay) {
            const ext = file.name.split('.').pop().toLowerCase();
            const icon = ext === 'pdf' ? '📄' : '📝';
            fileNameDisplay.innerHTML = `${icon} <strong>${file.name}</strong> (${(file.size / 1024).toFixed(1)} KB)`;
            fileNameDisplay.style.display = 'block';
        }
    }
}

// --- Form Loading State ---
function initFormLoading() {
    const analyzeForms = document.querySelectorAll('.analyze-form');

    analyzeForms.forEach(form => {
        form.addEventListener('submit', (e) => {
            const overlay = document.getElementById('loading-overlay');
            if (overlay) {
                overlay.classList.add('active');
            }

            // Disable submit buttons
            const buttons = form.querySelectorAll('button[type="submit"]');
            buttons.forEach(btn => {
                btn.disabled = true;
                btn.innerHTML = '<span class="spinner" style="width:18px;height:18px;border-width:2px;margin:0;"></span> Analyzing...';
            });
        });
    });
}

// --- Flash Message Auto-Dismiss ---
function initFlashAutoDismiss() {
    const flashMessages = document.querySelectorAll('.flash-message');

    flashMessages.forEach((msg, index) => {
        setTimeout(() => {
            msg.style.transition = 'all 0.5s ease-out';
            msg.style.opacity = '0';
            msg.style.transform = 'translateY(-10px)';
            setTimeout(() => msg.remove(), 500);
        }, 5000 + (index * 500));
    });
}

// --- Score Color Helper ---
function getScoreClass(score) {
    if (score >= 70) return 'score-high';
    if (score >= 40) return 'score-mid';
    return 'score-low';
}
