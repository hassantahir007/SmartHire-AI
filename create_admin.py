from getpass import getpass
from database import init_db, get_db
from werkzeug.security import generate_password_hash

def main():
    init_db()
    name=input('Administrator full name: ').strip()
    email=input('Administrator email: ').strip().lower()
    password=getpass('Administrator password (minimum 12 characters): ')
    if not name or '@' not in email or len(password)<12:
        print('Please provide a name, valid email and password of at least 12 characters.')
        return
    db=get_db()
    existing=db.execute('SELECT id FROM users WHERE email=?',(email,)).fetchone()
    if existing:
        print('This email already exists. Use the existing account or choose another email.')
        db.close(); return
    db.execute("INSERT INTO users(full_name,email,password_hash,role,account_status) VALUES(?,?,?,'admin','active')",
               (name,email,generate_password_hash(password)))
    db.commit(); db.close()
    print('Administrator account created. Sign in through the normal login page.')

if __name__=='__main__':
    main()
