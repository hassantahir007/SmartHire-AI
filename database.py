import os, re, sqlite3
DB_PATH = os.path.join(os.path.dirname(__file__), 'instance', 'smarthire.db')

def get_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys = ON')
    return db

def _add_column(db, table, definition):
    name = definition.split()[0]
    existing = {row['name'] for row in db.execute(f'PRAGMA table_info({table})')}
    if name not in existing:
        db.execute(f'ALTER TABLE {table} ADD COLUMN {definition}')

def init_db():
    db = get_db()
    db.executescript('''
    CREATE TABLE IF NOT EXISTS users(
      id INTEGER PRIMARY KEY AUTOINCREMENT, full_name TEXT NOT NULL,
      email TEXT NOT NULL UNIQUE, password_hash TEXT NOT NULL,
      role TEXT NOT NULL CHECK(role IN ('jobseeker','employer','admin')),
      company_name TEXT DEFAULT '', phone TEXT DEFAULT '', location TEXT DEFAULT '',
      industry TEXT DEFAULT '', website TEXT DEFAULT '', company_description TEXT DEFAULT '', profile_image TEXT DEFAULT '', account_status TEXT NOT NULL DEFAULT 'active', scam_flag INTEGER NOT NULL DEFAULT 0, scam_reason TEXT DEFAULT '',
      headline TEXT DEFAULT '', experience TEXT DEFAULT '', education TEXT DEFAULT '',
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS jobs(
      id INTEGER PRIMARY KEY AUTOINCREMENT, employer_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
      title TEXT NOT NULL, location TEXT NOT NULL, job_type TEXT NOT NULL,
      salary TEXT DEFAULT '', description TEXT NOT NULL, skills TEXT NOT NULL,
      status TEXT NOT NULL DEFAULT 'open', urgency TEXT NOT NULL DEFAULT 'standard',
      category TEXT DEFAULT '', work_mode TEXT DEFAULT 'On-site', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS resumes(
      id INTEGER PRIMARY KEY AUTOINCREMENT, jobseeker_id INTEGER NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
      filename TEXT NOT NULL, skills TEXT NOT NULL, is_public INTEGER NOT NULL DEFAULT 1,
      uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS applications(
      id INTEGER PRIMARY KEY AUTOINCREMENT, job_id INTEGER NOT NULL REFERENCES jobs(id) ON DELETE CASCADE,
      jobseeker_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
      status TEXT NOT NULL DEFAULT 'pending', match_score INTEGER NOT NULL DEFAULT 0,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, UNIQUE(job_id,jobseeker_id)
    );
    CREATE TABLE IF NOT EXISTS hiring_offers(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      employer_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
      jobseeker_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
      job_id INTEGER REFERENCES jobs(id) ON DELETE SET NULL,
      job_title TEXT NOT NULL, salary TEXT DEFAULT '', work_mode TEXT DEFAULT '',
      location TEXT DEFAULT '', message TEXT DEFAULT '',
      status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','accepted','declined')),
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, responded_at TIMESTAMP
    );
    ''')
    for col in ['profile_image TEXT DEFAULT \'\'', 'account_status TEXT NOT NULL DEFAULT \'active\'', 'scam_flag INTEGER NOT NULL DEFAULT 0', 'scam_reason TEXT DEFAULT \'\'', 'phone TEXT DEFAULT \'\'', 'location TEXT DEFAULT \'\'', 'industry TEXT DEFAULT \'\'', 'website TEXT DEFAULT \'\'', 'company_description TEXT DEFAULT \'\'', 'headline TEXT DEFAULT \'\'', 'experience TEXT DEFAULT \'\'', 'education TEXT DEFAULT \'\'']:
        _add_column(db, 'users', col)
    for col in ['urgency TEXT NOT NULL DEFAULT \'standard\'', 'category TEXT DEFAULT \'\'', 'work_mode TEXT DEFAULT \'On-site\'']:
        _add_column(db, 'jobs', col)
    _add_column(db, 'resumes', 'is_public INTEGER NOT NULL DEFAULT 1')
    db.commit(); db.close()

def _tokens(value):
    return set(re.findall(r'[a-zA-Z][a-zA-Z0-9+#.-]*', (value or '').lower()))

def calculate_skill_match(candidate_skills, required_skills):
    required, candidate = _tokens(required_skills), _tokens(candidate_skills)
    return round(100 * len(required & candidate) / len(required)) if required else 0
