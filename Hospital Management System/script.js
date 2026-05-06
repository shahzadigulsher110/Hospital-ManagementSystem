/**
 * CareFlow HMS - Main JavaScript File
 * Version: 1.0.0
 * Author: CareFlow Team
 */

// ==================== DOM CONTENT LOADED ====================
document.addEventListener('DOMContentLoaded', function() {
    console.log('CareFlow HMS - System Ready');
    
    // Initialize all components
    initAutoHideMessages();
    initFormValidation();
    initSearchFilter();
    initPrintButton();
    initDatePickers();
    initCharts();
    initTooltips();
    initModalHandlers();
    initTableSorting();
    initPatientSearch();
});

// ==================== AUTO HIDE FLASH MESSAGES ====================
function initAutoHideMessages() {
    const flashMessages = document.querySelectorAll('.flash');
    flashMessages.forEach(message => {
        setTimeout(() => {
            message.style.opacity = '0';
            setTimeout(() => {
                if (message.parentNode) {
                    message.remove();
                }
            }, 300);
        }, 5000);
    });
}

// ==================== FORM VALIDATION ====================
function initFormValidation() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            let isValid = true;
            const requiredFields = form.querySelectorAll('[required]');
            
            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    showFieldError(field, 'This field is required');
                } else {
                    clearFieldError(field);
                }
                
                // Email validation
                if (field.type === 'email' && field.value.trim()) {
                    if (!isValidEmail(field.value)) {
                        isValid = false;
                        showFieldError(field, 'Please enter a valid email address');
                    }
                }
                
                // Phone validation
                if (field.type === 'tel' && field.value.trim()) {
                    if (!isValidPhone(field.value)) {
                        isValid = false;
                        showFieldError(field, 'Please enter a valid phone number');
                    }
                }
                
                // Age validation
                if (field.name === 'age' && field.value) {
                    const age = parseInt(field.value);
                    if (age < 0 || age > 150) {
                        isValid = false;
                        showFieldError(field, 'Please enter a valid age (0-150)');
                    }
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                showNotification('Please fix the errors in the form', 'error');
            }
        });
    });
}

function showFieldError(field, message) {
    field.classList.add('error');
    let errorDiv = field.parentElement.querySelector('.error-message');
    if (!errorDiv) {
        errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        field.parentElement.appendChild(errorDiv);
    }
    errorDiv.textContent = message;
    errorDiv.style.color = '#f56565';
    errorDiv.style.fontSize = '0.75rem';
    errorDiv.style.marginTop = '0.25rem';
}

function clearFieldError(field) {
    field.classList.remove('error');
    const errorDiv = field.parentElement.querySelector('.error-message');
    if (errorDiv) {
        errorDiv.remove();
    }
}

function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function isValidPhone(phone) {
    const phoneRegex = /^[\d\s\-+()]{10,15}$/;
    return phoneRegex.test(phone);
}

// ==================== SEARCH & FILTER ====================
function initSearchFilter() {
    const searchInput = document.getElementById('searchInput');
    if (searchInput) {
        searchInput.addEventListener('keyup', function() {
            filterTable(this.value);
        });
    }
}

function filterTable(searchText) {
    const tables = document.querySelectorAll('table');
    searchText = searchText.toLowerCase();
    
    tables.forEach(table => {
        const rows = table.querySelectorAll('tbody tr');
        rows.forEach(row => {
            const text = row.textContent.toLowerCase();
            if (text.includes(searchText)) {
                row.style.display = '';
            } else {
                row.style.display = 'none';
            }
        });
    });
}

function filterByStatus(status) {
    const rows = document.querySelectorAll('table tbody tr');
    rows.forEach(row => {
        const statusCell = row.querySelector('td:nth-child(7)');
        if (statusCell) {
            if (status === 'all' || statusCell.textContent.toLowerCase().includes(status)) {
                row.style.display = '';
            } else {
                row.style.display = 'none';
            }
        }
    });
}

// ==================== PATIENT SEARCH ====================
function initPatientSearch() {
    const searchBtn = document.getElementById('searchPatientBtn');
    if (searchBtn) {
        searchBtn.addEventListener('click', function() {
            const patientId = document.getElementById('patientSearch').value;
            if (patientId) {
                window.location.href = `/patient/${patientId}`;
            }
        });
    }
}

function searchPatients() {
    const input = document.getElementById('patientSearch');
    const filter = input.value.toUpperCase();
    const table = document.getElementById('patientTable');
    
    if (table) {
        const rows = table.getElementsByTagName('tr');
        for (let i = 1; i < rows.length; i++) {
            const nameCell = rows[i].getElementsByTagName('td')[1];
            if (nameCell) {
                const nameValue = nameCell.textContent || nameCell.innerText;
                if (nameValue.toUpperCase().indexOf(filter) > -1) {
                    rows[i].style.display = '';
                } else {
                    rows[i].style.display = 'none';
                }
            }
        }
    }
}

// ==================== PRINT FUNCTION ====================
function initPrintButton() {
    const printBtn = document.getElementById('printBtn');
    if (printBtn) {
        printBtn.addEventListener('click', function() {
            printPatientRecord();
        });
    }
}

function printPatientRecord() {
    const printContent = document.querySelector('.card');
    if (printContent) {
        const originalContent = document.body.innerHTML;
        document.body.innerHTML = printContent.innerHTML;
        window.print();
        document.body.innerHTML = originalContent;
        location.reload();
    }
}

function printReport() {
    window.print();
}

// ==================== DATE PICKERS ====================
function initDatePickers() {
    const dateInputs = document.querySelectorAll('input[type="date"]');
    dateInputs.forEach(input => {
        if (!input.value) {
            const today = new Date().toISOString().split('T')[0];
            input.value = today;
        }
    });
}

// ==================== CHARTS & STATISTICS ====================
function initCharts() {
    const canvasElement = document.getElementById('statsChart');
    if (canvasElement && typeof Chart !== 'undefined') {
        createDashboardChart();
    }
}

function createDashboardChart() {
    const ctx = document.getElementById('statsChart').getContext('2d');
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
            datasets: [{
                label: 'Patient Admissions',
                data: [12, 19, 15, 17, 14, 23],
                backgroundColor: 'rgba(102, 126, 234, 0.5)',
                borderColor: 'rgba(102, 126, 234, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

// ==================== TOOLTIPS ====================
function initTooltips() {
    const tooltips = document.querySelectorAll('[data-tooltip]');
    tooltips.forEach(element => {
        element.addEventListener('mouseenter', function(e) {
            const tooltipText = this.getAttribute('data-tooltip');
            showTooltip(e, tooltipText);
        });
        
        element.addEventListener('mouseleave', function() {
            const tooltip = document.querySelector('.custom-tooltip');
            if (tooltip) {
                tooltip.remove();
            }
        });
    });
}

function showTooltip(event, text) {
    const tooltip = document.createElement('div');
    tooltip.className = 'custom-tooltip';
    tooltip.textContent = text;
    tooltip.style.position = 'absolute';
    tooltip.style.background = '#333';
    tooltip.style.color = 'white';
    tooltip.style.padding = '5px 10px';
    tooltip.style.borderRadius = '5px';
    tooltip.style.fontSize = '12px';
    tooltip.style.zIndex = '1000';
    tooltip.style.whiteSpace = 'nowrap';
    
    document.body.appendChild(tooltip);
    
    const rect = event.target.getBoundingClientRect();
    tooltip.style.left = rect.left + window.scrollX + 'px';
    tooltip.style.top = rect.bottom + window.scrollY + 5 + 'px';
}

// ==================== MODAL HANDLERS ====================
function initModalHandlers() {
    const modals = document.querySelectorAll('.modal');
    const closeButtons = document.querySelectorAll('.close-modal');
    
    closeButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const modal = this.closest('.modal');
            if (modal) {
                modal.style.display = 'none';
            }
        });
    });
    
    window.addEventListener('click', function(event) {
        modals.forEach(modal => {
            if (event.target === modal) {
                modal.style.display = 'none';
            }
        });
    });
}

function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'block';
    }
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'none';
    }
}

// ==================== TABLE SORTING ====================
function initTableSorting() {
    const sortableHeaders = document.querySelectorAll('.sortable');
    sortableHeaders.forEach(header => {
        header.addEventListener('click', function() {
            const table = this.closest('table');
            const columnIndex = Array.from(this.parentNode.children).indexOf(this);
            sortTable(table, columnIndex);
        });
    });
}

function sortTable(table, columnIndex) {
    const tbody = table.querySelector('tbody');
    const rows = Array.from(tbody.querySelectorAll('tr'));
    const isAscending = table.getAttribute('data-sort-order') !== 'asc';
    
    rows.sort((a, b) => {
        const aValue = a.children[columnIndex].textContent;
        const bValue = b.children[columnIndex].textContent;
        
        if (isAscending) {
            return aValue.localeCompare(bValue);
        } else {
            return bValue.localeCompare(aValue);
        }
    });
    
    rows.forEach(row => tbody.appendChild(row));
    table.setAttribute('data-sort-order', isAscending ? 'asc' : 'desc');
}

// ==================== CONFIRMATION DIALOGS ====================
function confirmAction(message, url) {
    if (confirm(message)) {
        window.location.href = url;
    }
    return false;
}

function deletePatient(patientId, patientName) {
    if (confirm(`Are you sure you want to delete patient "${patientName}"? This action cannot be undone.`)) {
        window.location.href = `/delete_patient/${patientId}`;
    }
    return false;
}

function deleteDoctor(doctorId, doctorName) {
    if (confirm(`Are you sure you want to remove Dr. "${doctorName}"? This action cannot be undone.`)) {
        window.location.href = `/delete_doctor/${doctorId}`;
    }
    return false;
}

function dischargePatient(patientId, patientName) {
    if (confirm(`Discharge patient "${patientName}"?`)) {
        window.location.href = `/discharge_patient/${patientId}`;
    }
    return false;
}

// ==================== NOTIFICATIONS ====================
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `flash ${type}`;
    notification.innerHTML = `
        <i class="fas ${getNotificationIcon(type)}"></i>
        ${message}
    `;
    
    const container = document.querySelector('.flash-messages');
    if (container) {
        container.appendChild(notification);
    } else {
        const newContainer = document.createElement('div');
        newContainer.className = 'flash-messages';
        document.body.appendChild(newContainer);
        newContainer.appendChild(notification);
    }
    
    setTimeout(() => {
        notification.style.opacity = '0';
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

function getNotificationIcon(type) {
    switch(type) {
        case 'success': return 'fa-check-circle';
        case 'error': return 'fa-exclamation-circle';
        case 'warning': return 'fa-exclamation-triangle';
        default: return 'fa-info-circle';
    }
}

// ==================== LOADING SPINNER ====================
function showLoading() {
    const spinner = document.createElement('div');
    spinner.id = 'loadingSpinner';
    spinner.innerHTML = `
        <div style="position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%); 
                    background: white; padding: 20px; border-radius: 10px; box-shadow: 0 0 20px rgba(0,0,0,0.2); 
                    z-index: 9999; text-align: center;">
            <div class="loading-spinner" style="width: 40px; height: 40px; border: 4px solid #f3f3f3; 
                        border-top: 4px solid #667eea; border-radius: 50%; animation: spin 1s linear infinite; margin: 0 auto;"></div>
            <p style="margin-top: 10px;">Loading...</p>
        </div>
        <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); z-index: 9998;"></div>
    `;
    document.body.appendChild(spinner);
}

function hideLoading() {
    const spinner = document.getElementById('loadingSpinner');
    if (spinner) {
        spinner.remove();
    }
}

// ==================== FORM AUTO-FILL ====================
function autoFillDoctorByDisease() {
    const diseaseInput = document.getElementById('disease');
    const doctorSelect = document.getElementById('doctor_id');
    
    if (diseaseInput && doctorSelect) {
        diseaseInput.addEventListener('blur', function() {
            const disease = this.value.toLowerCase();
            const options = doctorSelect.options;
            
            for (let i = 0; i < options.length; i++) {
                const spec = options[i].getAttribute('data-specialization') || '';
                if (disease.includes(spec.toLowerCase())) {
                    doctorSelect.value = options[i].value;
                    showNotification('Doctor auto-assigned based on disease!', 'success');
                    break;
                }
            }
        });
    }
}

// ==================== DARK MODE TOGGLE ====================
function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    const isDarkMode = document.body.classList.contains('dark-mode');
    localStorage.setItem('darkMode', isDarkMode);
    
    const icon = document.querySelector('#darkModeToggle i');
    if (icon) {
        if (isDarkMode) {
            icon.className = 'fas fa-sun';
        } else {
            icon.className = 'fas fa-moon';
        }
    }
}

function initDarkMode() {
    const savedMode = localStorage.getItem('darkMode');
    if (savedMode === 'true') {
        document.body.classList.add('dark-mode');
        const icon = document.querySelector('#darkModeToggle i');
        if (icon) icon.className = 'fas fa-sun';
    }
    
    const toggleBtn = document.getElementById('darkModeToggle');
    if (toggleBtn) {
        toggleBtn.addEventListener('click', toggleDarkMode);
    }
}

// ==================== EXPORT DATA ====================
function exportToCSV() {
    const table = document.querySelector('table');
    if (!table) return;
    
    const rows = table.querySelectorAll('tr');
    const csvData = [];
    
    rows.forEach(row => {
        const rowData = [];
        const cells = row.querySelectorAll('th, td');
        cells.forEach(cell => {
            rowData.push('"' + cell.textContent.replace(/"/g, '""') + '"');
        });
        csvData.push(rowData.join(','));
    });
    
    const blob = new Blob([csvData.join('\n')], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `careflow_export_${new Date().toISOString().split('T')[0]}.csv`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
    
    showNotification('Data exported successfully!', 'success');
}

// ==================== REFRESH DATA ====================
function refreshData() {
    showLoading();
    setTimeout(() => {
        location.reload();
    }, 500);
}

// ==================== CALCULATE AGE ====================
function calculateAge() {
    const dobInput = document.getElementById('dob');
    const ageInput = document.getElementById('age');
    
    if (dobInput && ageInput) {
        dobInput.addEventListener('change', function() {
            const dob = new Date(this.value);
            const today = new Date();
            let age = today.getFullYear() - dob.getFullYear();
            const monthDiff = today.getMonth() - dob.getMonth();
            
            if (monthDiff < 0 || (monthDiff === 0 && today.getDate() < dob.getDate())) {
                age--;
            }
            
            ageInput.value = age;
        });
    }
}

// ==================== VALIDATE DATE RANGE ====================
function validateDateRange(startDateId, endDateId) {
    const startDate = document.getElementById(startDateId);
    const endDate = document.getElementById(endDateId);
    
    if (startDate && endDate) {
        endDate.addEventListener('change', function() {
            if (startDate.value && this.value < startDate.value) {
                showNotification('End date cannot be before start date', 'error');
                this.value = startDate.value;
            }
        });
    }
}

// ==================== AUTO-RESIZE TEXTAREA ====================
function autoResizeTextarea() {
    const textareas = document.querySelectorAll('textarea');
    textareas.forEach(textarea => {
        textarea.addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = this.scrollHeight + 'px';
        });
    });
}

// ==================== KEYBOARD SHORTCUTS ====================
document.addEventListener('keydown', function(e) {
    // Ctrl + S to submit form
    if (e.ctrlKey && e.key === 's') {
        e.preventDefault();
        const form = document.querySelector('form');
        if (form) {
            form.dispatchEvent(new Event('submit'));
        }
    }
    
    // Ctrl + P to print
    if (e.ctrlKey && e.key === 'p') {
        e.preventDefault();
        printReport();
    }
});

// ==================== INITIALIZE ALL ====================
document.addEventListener('DOMContentLoaded', function() {
    initDarkMode();
    autoResizeTextarea();
    autoFillDoctorByDisease();
    calculateAge();
    validateDateRange('admit_date', 'discharge_date');
    
    // Add CSS animations
    const style = document.createElement('style');
    style.textContent = `
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .error {
            border-color: #f56565 !important;
        }
        
        .error-message {
            color: #f56565;
            font-size: 0.75rem;
            margin-top: 0.25rem;
        }
        
        .dark-mode {
            background: #1a202c;
        }
        
        .dark-mode .card,
        .dark-mode .stat-card,
        .dark-mode .doctor-card {
            background: #2d3748;
            color: white;
        }
        
        .sortable {
            cursor: pointer;
            user-select: none;
        }
        
        .sortable:hover {
            background: rgba(255,255,255,0.1);
        }
        
        .sortable:after {
            content: ' ⇅';
            opacity: 0.5;
        }
    `;
    document.head.appendChild(style);
});