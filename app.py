import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, send_from_directory, abort
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from database import init_db, get_db, calculate_skill_match

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, 'uploads', 'resumes')
PROFILE_DIR = os.path.join(BASE_DIR, 'uploads', 'profiles')
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(PROFILE_DIR, exist_ok=True)
app = Flask(__name__)
app.config.update(SECRET_KEY=os.environ.get('SECRET_KEY', 'smarthire-local-dev-key-change-before-deployment'), UPLOAD_FOLDER=UPLOAD_DIR, MAX_CONTENT_LENGTH=8*1024*1024)
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx'}
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}
init_db()

def login_required(fn):
    @wraps(fn)
    def wrapper(*a, **kw):
        if 'user_id' not in session:
            flash('Please sign in to continue.', 'warning'); return redirect(url_for('login'))
        return fn(*a, **kw)
    return wrapper

def role_required(*roles):
    def deco(fn):
        @wraps(fn)
        def wrapper(*a, **kw):
            if 'user_id' not in session: return redirect(url_for('login'))
            if session.get('role') not in roles: abort(403)
            return fn(*a, **kw)
        return wrapper
    return deco

def allowed_file(name): return '.' in name and name.rsplit('.',1)[1].lower() in ALLOWED_EXTENSIONS
def allowed_image(name): return '.' in name and name.rsplit('.',1)[1].lower() in ALLOWED_IMAGE_EXTENSIONS

@app.context_processor
def inject_user(): return {'current_user': session.get('full_name'), 'current_role': session.get('role')}

@app.route('/')
def home():
    db=get_db(); stats={'jobs':db.execute("SELECT COUNT(*) FROM jobs WHERE status='open'").fetchone()[0], 'companies':db.execute("SELECT COUNT(*) FROM users WHERE role='employer'").fetchone()[0], 'candidates':db.execute("SELECT COUNT(*) FROM users WHERE role='jobseeker'").fetchone()[0]}
    featured=db.execute("SELECT j.*,u.company_name,u.location AS company_location FROM jobs j JOIN users u ON u.id=j.employer_id WHERE j.status='open' ORDER BY CASE j.urgency WHEN 'urgent' THEN 0 ELSE 1 END,j.created_at DESC LIMIT 4").fetchall()
    return render_template('index.html',stats=stats,featured=featured)

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        role=request.form.get('role',''); name=request.form.get('full_name','').strip(); email=request.form.get('email','').strip().lower(); password=request.form.get('password','')
        company=request.form.get('company_name','').strip() if role=='employer' else ''
        if not name or not email or len(password)<8 or role not in ('jobseeker','employer') or (role=='employer' and not company):
            flash('Complete the required fields. Password must be at least 8 characters; company name is required for employers.','danger'); return render_template('register.html')
        photo=request.files.get('profile_image'); profile_image=''
        if photo and photo.filename:
            if not allowed_image(photo.filename):
                flash('Profile photo must be PNG, JPG or WEBP.','danger'); return render_template('register.html')
            profile_image=secure_filename(f"{email.split('@')[0]}_{photo.filename}")
            photo.save(os.path.join(PROFILE_DIR,profile_image))
        db=get_db()
        try:
            db.execute('''INSERT INTO users(full_name,email,password_hash,role,company_name,phone,location,industry,website,company_description,headline,experience,education,profile_image) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
             (name,email,generate_password_hash(password),role,company,request.form.get('phone','').strip(),(request.form.get('candidate_location','').strip() if role=='jobseeker' else request.form.get('location','').strip()),request.form.get('industry','').strip(),request.form.get('website','').strip(),request.form.get('company_description','').strip(),request.form.get('headline','').strip(),request.form.get('experience','').strip(),request.form.get('education','').strip(),profile_image))
            db.commit()
        except Exception:
            flash('That email is already registered. Sign in instead.','danger'); return render_template('register.html')
        flash('Your account has been created. Sign in to continue.','success'); return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        db=get_db(); user=db.execute('SELECT * FROM users WHERE email=?',(request.form.get('email','').strip().lower(),)).fetchone()
        if user and check_password_hash(user['password_hash'],request.form.get('password','')):
            if user['account_status'] != 'active':
                flash('This account is suspended. Contact the platform administrator.','danger'); return render_template('login.html')
            session.clear(); session.update(user_id=user['id'],full_name=user['full_name'],role=user['role']); return redirect(url_for('dashboard'))
        flash('Email or password is incorrect.','danger')
    return render_template('login.html')

@app.route('/logout')
def logout(): session.clear(); flash('You have signed out.','info'); return redirect(url_for('home'))

@app.route('/dashboard')
@login_required
def dashboard():
    return redirect(url_for('employer_dashboard' if session['role']=='employer' else ('admin_dashboard' if session['role']=='admin' else 'jobseeker_dashboard')))

@app.route('/jobs')
def jobs():
    q=request.args.get('q','').strip(); mode=request.args.get('mode',''); urgency=request.args.get('urgency','')
    db=get_db(); sql="SELECT j.*,u.company_name,u.location AS company_location FROM jobs j JOIN users u ON u.id=j.employer_id WHERE j.status='open'"; args=[]
    if q: sql+=' AND (j.title LIKE ? OR j.location LIKE ? OR j.skills LIKE ? OR j.category LIKE ? OR u.company_name LIKE ?)'; args += [f'%{q}%']*5
    if mode: sql+=' AND j.work_mode=?'; args.append(mode)
    if urgency: sql+=' AND j.urgency=?'; args.append(urgency)
    sql+=" ORDER BY CASE j.urgency WHEN 'urgent' THEN 0 ELSE 1 END,j.created_at DESC"
    return render_template('jobs.html',jobs=db.execute(sql,args).fetchall(),q=q,mode=mode,urgency=urgency)

@app.route('/jobs/<int:job_id>')
def job_detail(job_id):
    db=get_db(); job=db.execute('SELECT j.*,u.company_name,u.location AS company_location,u.industry,u.website,u.company_description FROM jobs j JOIN users u ON u.id=j.employer_id WHERE j.id=?',(job_id,)).fetchone()
    if not job: abort(404)
    return render_template('job_detail.html',job=job)

@app.route('/companies')
def companies():
    q=request.args.get('q','').strip(); db=get_db(); rows=db.execute("SELECT u.id,u.company_name,u.location,u.industry,u.website,u.company_description,COUNT(j.id) AS open_jobs FROM users u LEFT JOIN jobs j ON j.employer_id=u.id AND j.status='open' WHERE u.role='employer' AND (u.company_name LIKE ? OR u.location LIKE ? OR u.industry LIKE ?) GROUP BY u.id ORDER BY u.company_name",(f'%{q}%',)*3).fetchall()
    return render_template('companies.html',companies=rows,q=q)

@app.route('/companies/<int:company_id>')
def company_detail(company_id):
    db=get_db(); company=db.execute("SELECT * FROM users WHERE id=? AND role='employer'",(company_id,)).fetchone()
    if not company: abort(404)
    vacancies=db.execute("SELECT * FROM jobs WHERE employer_id=? AND status='open' ORDER BY created_at DESC",(company_id,)).fetchall()
    return render_template('company_detail.html',company=company,jobs=vacancies)

@app.route('/talent')
@role_required('employer','admin')
def talent():
    q=request.args.get('q','').strip(); db=get_db(); candidates=db.execute('''SELECT u.id,u.full_name,u.location,u.headline,u.experience,u.education,r.filename,r.skills,r.uploaded_at FROM users u JOIN resumes r ON r.jobseeker_id=u.id WHERE u.role='jobseeker' AND r.is_public=1 AND (u.full_name LIKE ? OR u.location LIKE ? OR u.headline LIKE ? OR r.skills LIKE ?) ORDER BY r.uploaded_at DESC''',(f'%{q}%',)*4).fetchall()
    return render_template('talent.html',candidates=candidates,q=q)

@app.route('/employer/dashboard')
@role_required('employer')
def employer_dashboard():
    db=get_db(); jobs=db.execute('SELECT * FROM jobs WHERE employer_id=? ORDER BY created_at DESC',(session['user_id'],)).fetchall()
    counts=db.execute("SELECT COUNT(*) AS total, SUM(CASE WHEN status='pending' THEN 1 ELSE 0 END) AS pending FROM applications WHERE job_id IN (SELECT id FROM jobs WHERE employer_id=?)",(session['user_id'],)).fetchone()
    candidate_count=db.execute('SELECT COUNT(*) FROM resumes WHERE is_public=1').fetchone()[0]
    offers=db.execute("SELECT COUNT(*) AS total, SUM(CASE WHEN status='pending' THEN 1 ELSE 0 END) AS pending FROM hiring_offers WHERE employer_id=?",(session['user_id'],)).fetchone()
    recent_applications=db.execute("""SELECT a.id,a.status,a.match_score,a.created_at,j.title AS job_title,u.id AS candidate_id,u.full_name,u.email,u.phone,r.filename,r.skills
      FROM applications a JOIN jobs j ON j.id=a.job_id JOIN users u ON u.id=a.jobseeker_id
      LEFT JOIN resumes r ON r.jobseeker_id=u.id WHERE j.employer_id=? ORDER BY a.created_at DESC""",(session['user_id'],)).fetchall()
    recent_offers=db.execute("""SELECT h.*,u.full_name FROM hiring_offers h JOIN users u ON u.id=h.jobseeker_id
      WHERE h.employer_id=? ORDER BY h.created_at DESC LIMIT 5""",(session['user_id'],)).fetchall()
    return render_template('employer_dashboard.html',jobs=jobs,counts=counts,candidate_count=candidate_count,offers=offers,recent_applications=recent_applications,recent_offers=recent_offers)

@app.route('/employer/jobs/new',methods=['GET','POST'])
@role_required('employer')
def create_job():
    if request.method=='POST':
        title=request.form.get('title','').strip(); location=request.form.get('location','').strip(); desc=request.form.get('description','').strip(); skills=request.form.get('skills','').strip()
        if not all([title,location,desc,skills]): flash('Complete all required vacancy fields.','danger'); return render_template('job_form.html')
        db=get_db(); db.execute('INSERT INTO jobs(employer_id,title,location,job_type,salary,description,skills,urgency,category,work_mode) VALUES(?,?,?,?,?,?,?,?,?,?)',(session['user_id'],title,location,request.form.get('job_type','Full-time'),request.form.get('salary','').strip(),desc,skills,request.form.get('urgency','standard'),request.form.get('category','').strip(),request.form.get('work_mode','On-site'))); db.commit()
        flash('Vacancy published successfully. Candidates can now discover and apply.','success'); return redirect(url_for('employer_dashboard'))
    return render_template('job_form.html')

@app.route('/employer/jobs/<int:job_id>/status/<status>', methods=['POST'])
@role_required('employer')
def employer_job_status(job_id,status):
    if status not in ('open','on_hold','closed'): abort(400)
    db=get_db()
    cur=db.execute('UPDATE jobs SET status=? WHERE id=? AND employer_id=?',(status,job_id,session['user_id']))
    if cur.rowcount == 0: abort(404)
    db.commit()
    flash('Vacancy status updated.','success')
    return redirect(url_for('employer_dashboard'))

@app.route('/employer/jobs/<int:job_id>/delete', methods=['POST'])
@role_required('employer')
def employer_delete_job(job_id):
    db=get_db()
    cur=db.execute('DELETE FROM jobs WHERE id=? AND employer_id=?',(job_id,session['user_id']))
    if cur.rowcount == 0: abort(404)
    db.commit()
    flash('Vacancy and its related applications were removed.','info')
    return redirect(url_for('employer_dashboard'))

@app.route('/employer/offers/new/<int:candidate_id>',methods=['GET','POST'])
@role_required('employer')
def create_hiring_offer(candidate_id):
    db=get_db()
    candidate=db.execute("""SELECT u.id,u.full_name,u.location,r.skills,r.is_public FROM users u JOIN resumes r ON r.jobseeker_id=u.id WHERE u.id=? AND u.role='jobseeker'""",(candidate_id,)).fetchone()
    if not candidate:
        abort(404)
    has_relationship=db.execute("SELECT 1 FROM applications a JOIN jobs j ON j.id=a.job_id WHERE a.jobseeker_id=? AND j.employer_id=? LIMIT 1",(candidate_id,session['user_id'])).fetchone()
    if not candidate['is_public'] and not has_relationship:
        abort(404)
    vacancies=db.execute("SELECT id,title,location,work_mode FROM jobs WHERE employer_id=? AND status='open' ORDER BY created_at DESC",(session['user_id'],)).fetchall()
    if request.method=='POST':
        job_id=request.form.get('job_id') or None
        job=None
        if job_id:
            job=db.execute("SELECT id,title,location,work_mode FROM jobs WHERE id=? AND employer_id=? AND status='open'",(job_id,session['user_id'])).fetchone()
            if not job:
                flash('Please select one of your active vacancies.','danger')
                return render_template('offer_form.html',candidate=candidate,vacancies=vacancies)
        title=job['title'] if job else request.form.get('job_title','').strip()
        location=job['location'] if job else request.form.get('location','').strip()
        work_mode=job['work_mode'] if job else request.form.get('work_mode','').strip()
        salary=request.form.get('salary','').strip(); message=request.form.get('message','').strip()
        if not title or not message:
            flash('Job title and offer message are required.','danger')
            return render_template('offer_form.html',candidate=candidate,vacancies=vacancies)
        db.execute("""INSERT INTO hiring_offers(employer_id,jobseeker_id,job_id,job_title,salary,work_mode,location,message)
          VALUES(?,?,?,?,?,?,?,?)""",(session['user_id'],candidate_id,job['id'] if job else None,title,salary,work_mode,location,message))
        db.commit(); flash('Hiring proposal sent to the candidate.','success'); return redirect(url_for('employer_dashboard'))
    return render_template('offer_form.html',candidate=candidate,vacancies=vacancies)

@app.route('/employer/offers')
@role_required('employer')
def employer_offers():
    db=get_db(); offers=db.execute("""SELECT h.*,u.full_name,u.email,u.phone FROM hiring_offers h JOIN users u ON u.id=h.jobseeker_id
      WHERE h.employer_id=? ORDER BY h.created_at DESC""",(session['user_id'],)).fetchall()
    return render_template('employer_offers.html',offers=offers)

@app.route('/jobseeker/offers')
@role_required('jobseeker')
def candidate_offers():
    db=get_db(); offers=db.execute("""SELECT h.*,u.company_name,u.location AS company_location,u.website FROM hiring_offers h
      JOIN users u ON u.id=h.employer_id WHERE h.jobseeker_id=? ORDER BY h.created_at DESC""",(session['user_id'],)).fetchall()
    return render_template('candidate_offers.html',offers=offers)

@app.route('/jobseeker/offer/<int:offer_id>/<action>',methods=['POST'])
@role_required('jobseeker')
def respond_hiring_offer(offer_id,action):
    if action not in ('accepted','declined'): abort(400)
    db=get_db(); offer=db.execute("SELECT id,status,job_id FROM hiring_offers WHERE id=? AND jobseeker_id=?",(offer_id,session['user_id'])).fetchone()
    if not offer: abort(404)
    if offer['status']!='pending':
        flash('You have already responded to this offer.','info')
    else:
        db.execute('UPDATE hiring_offers SET status=?,responded_at=CURRENT_TIMESTAMP WHERE id=?',(action,offer_id))
        if action=='accepted' and offer['job_id']:
            db.execute("UPDATE applications SET status='hired' WHERE job_id=? AND jobseeker_id=?",(offer['job_id'],session['user_id']))
        db.commit()
        flash('You accepted the hiring offer.' if action=='accepted' else 'You declined the hiring offer.','success' if action=='accepted' else 'info')
    return redirect(url_for('candidate_offers'))

@app.route('/employer/jobs/<int:job_id>/applications')
@role_required('employer')
def employer_applications(job_id):
    db=get_db(); job=db.execute('SELECT * FROM jobs WHERE id=? AND employer_id=?',(job_id,session['user_id'])).fetchone()
    if not job: abort(404)
    applicants=db.execute('''SELECT a.*,u.full_name,u.email,u.phone,u.location,r.filename,r.skills AS candidate_skills FROM applications a JOIN users u ON u.id=a.jobseeker_id LEFT JOIN resumes r ON r.jobseeker_id=u.id WHERE a.job_id=? ORDER BY a.created_at DESC''',(job_id,)).fetchall()
    return render_template('employer_applications.html',job=job,applicants=applicants)

@app.route('/employer/application/<int:application_id>/<action>',methods=['POST'])
@role_required('employer')
def update_application(application_id,action):
    if action not in ('shortlisted','rejected','hired','pending'): abort(400)
    db=get_db(); row=db.execute('SELECT a.id FROM applications a JOIN jobs j ON j.id=a.job_id WHERE a.id=? AND j.employer_id=?',(application_id,session['user_id'])).fetchone()
    if not row: abort(404)
    db.execute('UPDATE applications SET status=? WHERE id=?',(action,application_id)); db.commit(); flash('Candidate status updated.','success'); return redirect(request.referrer or url_for('employer_dashboard'))

@app.route('/jobseeker/dashboard')
@role_required('jobseeker')
def jobseeker_dashboard():
    db=get_db(); resume=db.execute('SELECT * FROM resumes WHERE jobseeker_id=?',(session['user_id'],)).fetchone()
    applications=db.execute('SELECT a.*,j.title,j.location,u.company_name FROM applications a JOIN jobs j ON j.id=a.job_id JOIN users u ON u.id=j.employer_id WHERE a.jobseeker_id=? ORDER BY a.created_at DESC',(session['user_id'],)).fetchall()
    offers=db.execute('SELECT h.*,u.company_name FROM hiring_offers h JOIN users u ON u.id=h.employer_id WHERE h.jobseeker_id=? ORDER BY h.created_at DESC',(session['user_id'],)).fetchall()
    matched=db.execute("SELECT j.*,u.company_name FROM jobs j JOIN users u ON u.id=j.employer_id WHERE j.status='open' ORDER BY j.created_at DESC LIMIT 6").fetchall()
    return render_template('jobseeker_dashboard.html',resume=resume,applications=applications,matched=matched,offers=offers)

@app.route('/jobseeker/resume',methods=['GET','POST'])
@role_required('jobseeker')
def upload_resume():
    db=get_db()
    if request.method=='POST':
        file=request.files.get('resume'); skills=request.form.get('skills','').strip(); is_public=1 if request.form.get('is_public')=='on' else 0
        if not file or not file.filename or not allowed_file(file.filename): flash('Upload a PDF, DOC or DOCX file.','danger'); return render_template('resume.html')
        if not skills: flash('Enter your skills separated by commas.','danger'); return render_template('resume.html')
        filename=secure_filename(file.filename); stored=f"candidate_{session['user_id']}_{filename}"; file.save(os.path.join(UPLOAD_DIR,stored))
        old=db.execute('SELECT filename FROM resumes WHERE jobseeker_id=?',(session['user_id'],)).fetchone()
        if old: db.execute('UPDATE resumes SET filename=?,skills=?,is_public=?,uploaded_at=CURRENT_TIMESTAMP WHERE jobseeker_id=?',(stored,skills,is_public,session['user_id']))
        else: db.execute('INSERT INTO resumes(jobseeker_id,filename,skills,is_public) VALUES(?,?,?,?)',(session['user_id'],stored,skills,is_public))
        db.commit(); flash('Your CV has been uploaded and profile updated.','success'); return redirect(url_for('jobseeker_dashboard'))
    resume=db.execute('SELECT * FROM resumes WHERE jobseeker_id=?',(session['user_id'],)).fetchone(); return render_template('resume.html',resume=resume)

@app.route('/resume/<int:user_id>')
@role_required('employer','admin','jobseeker')
def download_resume(user_id):
    db=get_db(); resume=db.execute('SELECT * FROM resumes WHERE jobseeker_id=?',(user_id,)).fetchone()
    if not resume: abort(404)
    if session['role']=='jobseeker' and session['user_id']!=user_id: abort(403)
    if session['role']=='employer' and not resume['is_public']:
        allowed=db.execute('SELECT 1 FROM applications a JOIN jobs j ON j.id=a.job_id WHERE a.jobseeker_id=? AND j.employer_id=?',(user_id,session['user_id'])).fetchone()
        if not allowed: abort(403)
    return send_from_directory(UPLOAD_DIR,resume['filename'],as_attachment=True)

@app.route('/jobs/<int:job_id>/apply',methods=['POST'])
@role_required('jobseeker')
def apply_job(job_id):
    db=get_db(); job=db.execute("SELECT * FROM jobs WHERE id=? AND status='open'",(job_id,)).fetchone(); resume=db.execute('SELECT * FROM resumes WHERE jobseeker_id=?',(session['user_id'],)).fetchone()
    if not job: abort(404)
    if not resume: flash('Upload your CV before applying.','warning'); return redirect(url_for('upload_resume'))
    score=calculate_skill_match(resume['skills'],job['skills'])
    try: db.execute('INSERT INTO applications(job_id,jobseeker_id,match_score) VALUES(?,?,?)',(job_id,session['user_id'],score)); db.commit()
    except Exception: flash('You have already applied for this vacancy.','info'); return redirect(url_for('job_detail',job_id=job_id))
    flash(f'Application sent successfully. Your skills match score is {score}%.','success'); return redirect(url_for('jobseeker_dashboard'))

@app.route('/admin/dashboard')
@role_required('admin')
def admin_dashboard():
    db=get_db()
    stats={
      'users':db.execute('SELECT COUNT(*) FROM users').fetchone()[0],
      'candidates':db.execute("SELECT COUNT(*) FROM users WHERE role='jobseeker'").fetchone()[0],
      'companies':db.execute("SELECT COUNT(*) FROM users WHERE role='employer'").fetchone()[0],
      'jobs':db.execute('SELECT COUNT(*) FROM jobs').fetchone()[0],
      'open_jobs':db.execute("SELECT COUNT(*) FROM jobs WHERE status='open'").fetchone()[0],
      'applications':db.execute('SELECT COUNT(*) FROM applications').fetchone()[0],
      'flagged':db.execute('SELECT COUNT(*) FROM users WHERE scam_flag=1').fetchone()[0],
      'suspended':db.execute("SELECT COUNT(*) FROM users WHERE account_status='suspended'").fetchone()[0]
    }
    users=db.execute("""SELECT u.id,u.full_name,u.email,u.role,u.company_name,u.phone,u.location,u.industry,u.website,u.company_description,u.headline,u.experience,u.education,u.created_at,u.profile_image,u.account_status,u.scam_flag,u.scam_reason,
      (SELECT COUNT(*) FROM applications a WHERE a.jobseeker_id=u.id) AS application_count,
      (SELECT COUNT(*) FROM jobs j WHERE j.employer_id=u.id) AS vacancy_count
      FROM users u WHERE u.role!='admin' ORDER BY u.created_at DESC""").fetchall()
    jobs=db.execute("""SELECT j.*,u.company_name,u.email AS employer_email FROM jobs j JOIN users u ON u.id=j.employer_id ORDER BY j.created_at DESC""").fetchall()
    return render_template('admin_dashboard.html',stats=stats,users=users,jobs=jobs)

@app.route('/admin/user/<int:user_id>/flag', methods=['POST'])
@role_required('admin')
def admin_flag_user(user_id):
    reason=request.form.get('reason','').strip()
    db=get_db(); row=db.execute("SELECT id,role FROM users WHERE id=? AND role!='admin'",(user_id,)).fetchone()
    if not row: abort(404)
    db.execute('UPDATE users SET scam_flag=1,scam_reason=? WHERE id=?',(reason or 'Flagged for administrator review',user_id)); db.commit()
    flash('Account flagged for review. A flag is an internal warning, not proof of fraud.','warning')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/user/<int:user_id>/unflag', methods=['POST'])
@role_required('admin')
def admin_unflag_user(user_id):
    db=get_db(); db.execute("UPDATE users SET scam_flag=0,scam_reason='' WHERE id=? AND role!='admin'",(user_id,)); db.commit()
    flash('Account flag removed.','success'); return redirect(url_for('admin_dashboard'))

@app.route('/admin/user/<int:user_id>/status/<status>', methods=['POST'])
@role_required('admin')
def admin_user_status(user_id,status):
    if status not in ('active','suspended'): abort(400)
    db=get_db(); cur=db.execute("UPDATE users SET account_status=? WHERE id=? AND role!='admin'",(status,user_id))
    if cur.rowcount==0: abort(404)
    db.commit(); flash('Account status updated.','success'); return redirect(url_for('admin_dashboard'))

@app.route('/admin/user/<int:user_id>/delete', methods=['POST'])
@role_required('admin')
def admin_delete_user(user_id):
    db=get_db()
    user=db.execute("SELECT id,profile_image FROM users WHERE id=? AND role!='admin'",(user_id,)).fetchone()
    resume_rows=db.execute('SELECT filename FROM resumes WHERE jobseeker_id=?',(user_id,)).fetchall()
    if not user: abort(404)
    db.execute('DELETE FROM users WHERE id=?',(user_id,)); db.commit()
    for resume_row in resume_rows:
        try: os.remove(os.path.join(UPLOAD_DIR,resume_row['filename']))
        except OSError: pass
    if user['profile_image']:
        try: os.remove(os.path.join(PROFILE_DIR,user['profile_image']))
        except OSError: pass
    flash('Account and related platform records deleted.','info')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/profile-image/<int:user_id>')
@role_required('admin')
def admin_profile_image(user_id):
    db=get_db(); user=db.execute("SELECT profile_image FROM users WHERE id=?",(user_id,)).fetchone()
    if not user or not user['profile_image']: abort(404)
    return send_from_directory(PROFILE_DIR,user['profile_image'])

@app.route('/admin/job/<int:job_id>/status/<status>', methods=['POST'])
@role_required('admin')
def admin_job_status(job_id,status):
    if status not in ('open','on_hold','closed'): abort(400)
    db=get_db(); cur=db.execute('UPDATE jobs SET status=? WHERE id=?',(status,job_id))
    if cur.rowcount==0: abort(404)
    db.commit(); flash('Vacancy status updated.','success'); return redirect(url_for('admin_dashboard'))

@app.route('/admin/job/<int:job_id>/delete', methods=['POST'])
@role_required('admin')
def admin_delete_job(job_id):
    db=get_db(); cur=db.execute('DELETE FROM jobs WHERE id=?',(job_id,))
    if cur.rowcount==0: abort(404)
    db.commit(); flash('Vacancy and related applications deleted.','info'); return redirect(url_for('admin_dashboard'))

@app.errorhandler(403)
def forbidden(e): return render_template('error.html',code=403,message='You do not have permission to access this page.'),403
@app.errorhandler(404)
def not_found(e): return render_template('error.html',code=404,message='The page or record you requested could not be found.'),404

if __name__=='__main__': app.run(debug=True)
