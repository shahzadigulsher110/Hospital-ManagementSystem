from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'careflow_secret_key_2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///careflow.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ==================== MODELS ====================

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    full_name = db.Column(db.String(100))
    role = db.Column(db.String(50), default='staff')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Doctor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    experience = db.Column(db.Integer, default=5)
    qualification = db.Column(db.String(200))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    fee = db.Column(db.Integer, default=500)
    available = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    blood_group = db.Column(db.String(5))
    disease = db.Column(db.String(200), nullable=False)
    symptoms = db.Column(db.Text)
    address = db.Column(db.Text)
    allergies = db.Column(db.Text)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctor.id'))
    doctor = db.relationship('Doctor', backref='patients')
    admit_date = db.Column(db.DateTime, default=datetime.utcnow)
    discharge_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='admitted')
    bill_amount = db.Column(db.Integer, default=0)

# ==================== AUTO DOCTOR ASSIGNMENT FUNCTION ====================

def auto_assign_doctor(disease):
    """Automatically assign the best doctor based on disease symptoms"""
    d = disease.lower()
    
    # Complete disease to specialization mapping
    if any(word in d for word in ['brain', 'nerve', 'headache', 'migraine', 'seizure', 'stroke', 'paralysis', 'parkinson', 'alzheimer', 'memory loss', 'dementia']):
        return Doctor.query.filter_by(specialization='Neurologist').first()
    
    elif any(word in d for word in ['heart', 'chest pain', 'heart attack', 'bp', 'hypertension', 'cardiac', 'palpitations', 'cholesterol']):
        return Doctor.query.filter_by(specialization='Cardiologist').first()
    
    elif any(word in d for word in ['bone', 'joint', 'fracture', 'arthritis', 'back pain', 'knee', 'shoulder', 'spine', 'orthopedic']):
        return Doctor.query.filter_by(specialization='Orthopedic').first()
    
    elif any(word in d for word in ['child', 'baby', 'infant', 'kid', 'pediatric', 'newborn', 'toddler', 'teenager']):
        return Doctor.query.filter_by(specialization='Pediatrician').first()
    
    elif any(word in d for word in ['skin', 'rash', 'acne', 'psoriasis', 'eczema', 'allergy', 'itching', 'dermatitis', 'hair']):
        return Doctor.query.filter_by(specialization='Dermatologist').first()
    
    elif any(word in d for word in ['eye', 'vision', 'cataract', 'glaucoma', 'retina', 'blindness', 'conjunctivitis']):
        return Doctor.query.filter_by(specialization='Ophthalmologist').first()
    
    elif any(word in d for word in ['ear', 'nose', 'throat', 'sinus', 'tonsil', 'hearing', 'ent']):
        return Doctor.query.filter_by(specialization='ENT Specialist').first()
    
    elif any(word in d for word in ['kidney', 'urine', 'dialysis', 'renal', 'stone', 'bladder']):
        return Doctor.query.filter_by(specialization='Nephrologist').first()
    
    elif any(word in d for word in ['stomach', 'diarrhea', 'constipation', 'gas', 'acidity', 'ulcer', 'liver', 'vomiting', 'nausea', 'indigestion']):
        return Doctor.query.filter_by(specialization='Gastroenterologist').first()
    
    elif any(word in d for word in ['lung', 'asthma', 'cough', 'pneumonia', 'breathing', 'tb', 'bronchitis', 'respiratory']):
        return Doctor.query.filter_by(specialization='Pulmonologist').first()
    
    elif any(word in d for word in ['diabetes', 'thyroid', 'sugar', 'hormone', 'insulin', 'metabolism']):
        return Doctor.query.filter_by(specialization='Endocrinologist').first()
    
    elif any(word in d for word in ['cancer', 'tumor', 'oncology', 'malignant', 'chemotherapy']):
        return Doctor.query.filter_by(specialization='Oncologist').first()
    
    elif any(word in d for word in ['depression', 'anxiety', 'stress', 'mental', 'insomnia', 'bipolar', 'schizophrenia']):
        return Doctor.query.filter_by(specialization='Psychiatrist').first()
    
    elif any(word in d for word in ['pregnancy', 'women', 'menstrual', 'gynecology', 'obstetrics', 'pcos']):
        return Doctor.query.filter_by(specialization='Gynecologist').first()
    
    elif any(word in d for word in ['urinary', 'prostate', 'incontinence', 'urology']):
        return Doctor.query.filter_by(specialization='Urologist').first()
    
    elif any(word in d for word in ['tooth', 'teeth', 'dental', 'gum', 'cavity', 'root canal']):
        return Doctor.query.filter_by(specialization='Dentist').first()
    
    elif any(word in d for word in ['surgery', 'operation', 'appendicitis', 'hernia', 'gallbladder']):
        return Doctor.query.filter_by(specialization='Surgeon').first()
    
    elif any(word in d for word in ['blood', 'anemia', 'hemoglobin', 'platelet', 'clotting']):
        return Doctor.query.filter_by(specialization='Hematologist').first()
    
    elif any(word in d for word in ['fever', 'infection', 'viral', 'bacterial', 'malaria', 'dengue', 'typhoid']):
        return Doctor.query.filter_by(specialization='Infectious Disease Specialist').first()
    
    elif any(word in d for word in ['arthritis', 'rheumatoid', 'autoimmune', 'lupus', 'gout']):
        return Doctor.query.filter_by(specialization='Rheumatologist').first()
    
    else:
        # Default to General Physician
        return Doctor.query.filter_by(specialization='General Physician').first()

# ==================== DATABASE INITIALIZATION ====================

with app.app_context():
    # Drop and recreate all tables
    db.drop_all()
    db.create_all()
    
    print("="*70)
    print("🏥 CAREFLOW HOSPITAL MANAGEMENT SYSTEM")
    print("="*70)
    
    # Create Admin User
    admin = User(
        username='admin',
        email='admin@careflow.com',
        password=generate_password_hash('admin123'),
        full_name='System Administrator',
        role='admin'
    )
    db.session.add(admin)
    
    # Create All Doctors (Complete List)
    doctors_data = [
        # Core Specialists
        ('Dr. Rajesh Kumar', 'Neurologist', 15, 'MD, DM (Neurology)', '9876543210', 'rajesh@careflow.com', 1200),
        ('Dr. Priya Sharma', 'Cardiologist', 12, 'MD, DM (Cardiology)', '9876543211', 'priya@careflow.com', 1500),
        ('Dr. Amit Patel', 'Orthopedic', 10, 'MS (Ortho)', '9876543212', 'amit@careflow.com', 1000),
        ('Dr. Neha Gupta', 'Pediatrician', 8, 'MD (Pediatrics)', '9876543213', 'neha@careflow.com', 800),
        ('Dr. Suresh Reddy', 'Dermatologist', 11, 'MD (Dermatology)', '9876543214', 'suresh@careflow.com', 900),
        ('Dr. Anita Desai', 'Ophthalmologist', 9, 'MS (Ophthalmology)', '9876543215', 'anita@careflow.com', 800),
        ('Dr. Vikram Singh', 'ENT Specialist', 7, 'MS (ENT)', '9876543216', 'vikram@careflow.com', 700),
        ('Dr. Meera Joshi', 'Nephrologist', 14, 'DM (Nephrology)', '9876543217', 'meera@careflow.com', 1100),
        ('Dr. Arjun Nair', 'Gastroenterologist', 10, 'DM (Gastro)', '9876543218', 'arjun@careflow.com', 1000),
        ('Dr. Sunita Verma', 'Pulmonologist', 13, 'MD (Pulmonology)', '9876543219', 'sunita@careflow.com', 900),
        ('Dr. Ravi Shankar', 'Endocrinologist', 12, 'DM (Endocrinology)', '9876543220', 'ravi@careflow.com', 1000),
        ('Dr. Pooja Mehta', 'Oncologist', 16, 'DM (Oncology)', '9876543221', 'pooja@careflow.com', 2000),
        ('Dr. Manoj Tiwari', 'Psychiatrist', 11, 'MD (Psychiatry)', '9876543222', 'manoj@careflow.com', 1000),
        ('Dr. Kavita Singh', 'General Physician', 6, 'MD (Medicine)', '9876543223', 'kavita@careflow.com', 500),
        ('Dr. Anil Kapoor', 'Gynecologist', 9, 'MS (Gynae)', '9876543224', 'anil@careflow.com', 900),
        ('Dr. Umesh Kumar', 'Urologist', 13, 'MCh (Urology)', '9876543225', 'umesh@careflow.com', 1200),
        ('Dr. Deepa Nair', 'Dentist', 5, 'BDS, MDS', '9876543226', 'deepa@careflow.com', 400),
        ('Dr. Sanjay Gupta', 'Surgeon', 18, 'MS (Surgery)', '9876543227', 'sanjay@careflow.com', 1800),
        ('Dr. Richa Sharma', 'Hematologist', 10, 'DM (Hematology)', '9876543228', 'richa@careflow.com', 1300),
        ('Dr. Vikas Mehra', 'Infectious Disease Specialist', 8, 'MD (Infectious Diseases)', '9876543229', 'vikas@careflow.com', 1000),
        ('Dr. Shalini Jain', 'Rheumatologist', 10, 'DM (Rheumatology)', '9876543230', 'shalini@careflow.com', 1100),
    ]
    
    for name, spec, exp, qual, phone, email, fee in doctors_data:
        doctor = Doctor(
            name=name,
            specialization=spec,
            experience=exp,
            qualification=qual,
            phone=phone,
            email=email,
            fee=fee
        )
        db.session.add(doctor)
    
    db.session.commit()
    
    print("✅ Database Created Successfully!")
    print(f"✅ Admin User: admin / admin123")
    print(f"✅ Total Doctors: {Doctor.query.count()}")
    print(f"✅ Total Specializations: 20+")
    print("="*70)
    print()

# ==================== ROUTES ====================

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['full_name'] = user.full_name
            session['role'] = user.role
            flash(f'Welcome back, {user.full_name or user.username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials! Use: admin / admin123', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        full_name = request.form.get('full_name', '')
        
        # Check if user exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'error')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered!', 'error')
            return redirect(url_for('register'))
        
        # Create new user
        user = User(
            username=username,
            email=email,
            password=generate_password_hash(password),
            full_name=full_name
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    """Main dashboard with statistics"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    # Statistics
    total_patients = Patient.query.count()
    admitted_patients = Patient.query.filter_by(status='admitted').count()
    discharged_patients = Patient.query.filter_by(status='discharged').count()
    total_doctors = Doctor.query.count()
    available_doctors = Doctor.query.filter_by(available=True).count()
    
    # Revenue calculation
    revenue = db.session.query(db.func.sum(Patient.bill_amount)).scalar() or 0
    
    # Recent patients
    recent_patients = Patient.query.order_by(Patient.admit_date.desc()).limit(6).all()
    
    return render_template('dashboard.html',
                         total_patients=total_patients,
                         admitted_patients=admitted_patients,
                         discharged_patients=discharged_patients,
                         total_doctors=total_doctors,
                         available_doctors=available_doctors,
                         revenue=revenue,
                         recent_patients=recent_patients)

@app.route('/admit_patient', methods=['GET', 'POST'])
def admit_patient():
    """Admit a new patient with auto doctor assignment"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        try:
            # Get form data
            name = request.form.get('name', '').strip()
            age = request.form.get('age', '')
            gender = request.form.get('gender', '')
            phone = request.form.get('phone', '')
            email = request.form.get('email', '')
            blood_group = request.form.get('blood_group', '')
            disease = request.form.get('disease', '').strip()
            symptoms = request.form.get('symptoms', '')
            address = request.form.get('address', '')
            allergies = request.form.get('allergies', '')
            
            # Validation
            if not name:
                flash('Patient name is required!', 'error')
                return redirect(url_for('admit_patient'))
            if not age:
                flash('Age is required!', 'error')
                return redirect(url_for('admit_patient'))
            if not disease:
                flash('Disease is required!', 'error')
                return redirect(url_for('admit_patient'))
            if not gender:
                flash('Gender is required!', 'error')
                return redirect(url_for('admit_patient'))
            
            # Auto assign doctor based on disease
            doctor = auto_assign_doctor(disease)
            if not doctor:
                doctor = Doctor.query.first()
            
            # Create patient record
            patient = Patient(
                name=name,
                age=int(age),
                gender=gender,
                phone=phone,
                email=email,
                blood_group=blood_group,
                disease=disease,
                symptoms=symptoms,
                address=address,
                allergies=allergies,
                doctor_id=doctor.id
            )
            
            db.session.add(patient)
            db.session.commit()
            
            flash(f'✅ PATIENT ADMITTED: {name}', 'success')
            flash(f'👨‍⚕️ Assigned to: Dr. {doctor.name} ({doctor.specialization})', 'success')
            return redirect(url_for('dashboard'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error: {str(e)}', 'error')
            return redirect(url_for('admit_patient'))
    
    return render_template('admit_patient.html')

@app.route('/patients')
def patient_list():
    """List all patients"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    patients = Patient.query.order_by(Patient.admit_date.desc()).all()
    return render_template('patient_list.html', patients=patients)

@app.route('/patient/<int:id>')
def patient_details(id):
    """View patient details"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    patient = Patient.query.get_or_404(id)
    return render_template('patient_details.html', patient=patient)

@app.route('/discharge/<int:id>')
def discharge_patient(id):
    """Discharge a patient and calculate bill"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    patient = Patient.query.get_or_404(id)
    
    # Calculate bill amount
    days = (datetime.utcnow() - patient.admit_date).days or 1
    room_charges = days * 1000
    doctor_fee = patient.doctor.fee if patient.doctor else 500
    total_bill = room_charges + doctor_fee + 500  # +500 for miscellaneous
    
    patient.status = 'discharged'
    patient.discharge_date = datetime.utcnow()
    patient.bill_amount = total_bill
    
    db.session.commit()
    
    flash(f'✅ Patient {patient.name} discharged successfully!', 'success')
    flash(f'💰 Total Bill: ${total_bill} (Room: ${room_charges} + Doctor: ${doctor_fee} + Others: $500)', 'success')
    return redirect(url_for('patient_list'))

@app.route('/delete_patient/<int:id>')
def delete_patient(id):
    """Delete patient record"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    patient = Patient.query.get_or_404(id)
    name = patient.name
    db.session.delete(patient)
    db.session.commit()
    
    flash(f'Patient {name} record deleted permanently!', 'success')
    return redirect(url_for('patient_list'))

@app.route('/doctors')
def doctors():
    """List all doctors"""
    doctors_list = Doctor.query.all()
    return render_template('doctors.html', doctors=doctors_list)

@app.route('/add_doctor', methods=['GET', 'POST'])
def add_doctor():
    """Add a new doctor"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        try:
            name = request.form.get('name', '').strip()
            specialization = request.form.get('specialization', '')
            experience = request.form.get('experience', '')
            qualification = request.form.get('qualification', '')
            phone = request.form.get('phone', '')
            email = request.form.get('email', '')
            fee = request.form.get('fee', 500)
            
            if not name or not specialization:
                flash('Name and Specialization are required!', 'error')
                return redirect(url_for('add_doctor'))
            
            doctor = Doctor(
                name=name,
                specialization=specialization,
                experience=int(experience) if experience else 5,
                qualification=qualification,
                phone=phone,
                email=email,
                fee=int(fee)
            )
            db.session.add(doctor)
            db.session.commit()
            
            flash(f'✅ Dr. {name} added successfully!', 'success')
            return redirect(url_for('doctors'))
            
        except Exception as e:
            flash(f'Error: {str(e)}', 'error')
            return redirect(url_for('add_doctor'))
    
    return render_template('add_doctor.html')

@app.route('/delete_doctor/<int:id>')
def delete_doctor(id):
    """Delete a doctor"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    doctor = Doctor.query.get_or_404(id)
    name = doctor.name
    db.session.delete(doctor)
    db.session.commit()
    
    flash(f'Dr. {name} removed from system!', 'success')
    return redirect(url_for('doctors'))

# ==================== RUN THE APPLICATION ====================

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🚀 CAREFLOW HOSPITAL MANAGEMENT SYSTEM")
    print("="*70)
    print("📍 Server URL: http://127.0.0.1:5000")
    print("👤 Admin Login: admin")
    print("🔑 Admin Password: admin123")
    print("="*70)
    print("\n✨ System is ready! Open your browser and start using.\n")
    app.run(debug=True, host='0.0.0.0', port=5000)