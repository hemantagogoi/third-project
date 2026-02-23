"""
Initialization script for college question paper generator.
Run this script to set up initial data:
- Create admin user
- Create default programs (BA, BSc, BCom)
- Create sample departments, semesters, and subjects

Usage: python init_college.py
"""
import os
import sys

# Add the project to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flaskapp import create_app, db, bcrypt
from flaskapp.config import DevelopmentConfig
from flaskapp.models import Admin, Program, Department, Semester, Subject

def init_admin():
    """Create default admin user"""
    admin_email = "admin@college.edu"
    admin_password = "admin123"
    admin_username = "admin"

    existing = Admin.query.filter_by(email=admin_email).first()
    if existing:
        print(f"Admin user already exists: {admin_email}")
        return

    hashed_pw = bcrypt.generate_password_hash(admin_password).decode("utf-8")
    admin = Admin(
        username=admin_username,
        email=admin_email,
        password=hashed_pw
    )
    db.session.add(admin)
    db.session.commit()
    print(f"Admin user created: {admin_email} / {admin_password}")


def init_programs():
    """Create default programs"""
    programs_data = [
        {"name": "Bachelor of Arts (BA)", "duration": 3},
        {"name": "Bachelor of Science (BSc)", "duration": 3},
        {"name": "Bachelor of Commerce (BCom)", "duration": 3},
        {"name": "Bachelor of Computer Applications (BCA)", "duration": 3},
        {"name": "Bachelor of Business Administration (BBA)", "duration": 3},
    ]

    for prog_data in programs_data:
        existing = Program.query.filter_by(name=prog_data["name"]).first()
        if not existing:
            program = Program(
                name=prog_data["name"],
                duration_years=prog_data["duration"]
            )
            db.session.add(program)
            print(f"Created program: {prog_data['name']}")

    db.session.commit()


def init_sample_data():
    """Create sample departments, semesters and subjects for BA and BSc"""
    # Get programs
    ba = Program.query.filter_by(name="Bachelor of Arts (BA)").first()
    bsc = Program.query.filter_by(name="Bachelor of Science (BSc)").first()

    if ba:
        # BA Departments
        ba_depts = ["English", "History", "Political Science", "Economics", "Psychology"]
        for dept_name in ba_depts:
            existing = Department.query.filter_by(name=dept_name, program_id=ba.id).first()
            if not existing:
                dept = Department(name=dept_name, program_id=ba.id)
                db.session.add(dept)
                db.session.flush()

                # Create 6 semesters for each department
                for i in range(1, 7):
                    sem = Semester(number=i, department_id=dept.id)
                    db.session.add(sem)
                    db.session.flush()

                    # Add sample subjects
                    if i == 1:
                        subjects = [f"Introduction to {dept_name}", "Communication Skills", "Computer Fundamentals"]
                    elif i == 2:
                        subjects = [f"{dept_name} - Core II", "Research Methods", "Environmental Studies"]
                    elif i == 3:
                        subjects = [f"{dept_name} - Core III", "Statistical Methods", "Elective I"]
                    elif i == 4:
                        subjects = [f"{dept_name} - Core IV", "Research Project", "Elective II"]
                    elif i == 5:
                        subjects = [f"{dept_name} - Core V", "Advanced Topics", "Elective III"]
                    else:
                        subjects = [f"{dept_name} - Core VI", "Final Project", "Professional Skills"]

                    for subj_name in subjects:
                        subject = Subject(
                            name=subj_name,
                            code=f"{dept_name[:3].upper()}{i}0{subjects.index(subj_name)+1}",
                            semester_id=sem.id
                        )
                        db.session.add(subject)

                print(f"Created BA department: {dept_name} with 6 semesters")

    if bsc:
        # BSc Departments
        bsc_depts = ["Physics", "Chemistry", "Mathematics", "Biology", "Computer Science"]
        for dept_name in bsc_depts:
            existing = Department.query.filter_by(name=dept_name, program_id=bsc.id).first()
            if not existing:
                dept = Department(name=dept_name, program_id=bsc.id)
                db.session.add(dept)
                db.session.flush()

                # Create 6 semesters for each department
                for i in range(1, 7):
                    sem = Semester(number=i, department_id=dept.id)
                    db.session.add(sem)
                    db.session.flush()

                    # Add sample subjects
                    if i == 1:
                        subjects = [f"{dept_name} Fundamentals", "Mathematics I", "Physics I"]
                    elif i == 2:
                        subjects = [f"{dept_name} - Core II", "Mathematics II", "Chemistry"]
                    elif i == 3:
                        subjects = [f"{dept_name} - Core III", "Mathematics III", "Lab Work I"]
                    elif i == 4:
                        subjects = [f"{dept_name} - Core IV", "Research Methods", "Lab Work II"]
                    elif i == 5:
                        subjects = [f"{dept_name} - Advanced", "Project Work", "Elective"]
                    else:
                        subjects = [f"{dept_name} - Final", "Project Thesis", "Practical Exam"]

                    for subj_name in subjects:
                        subject = Subject(
                            name=subj_name,
                            code=f"{dept_name[:3].upper()}{i}0{subjects.index(subj_name)+1}",
                            semester_id=sem.id
                        )
                        db.session.add(subject)

                print(f"Created BSc department: {dept_name} with 6 semesters")

    db.session.commit()


def main():
    app = create_app(config_class=DevelopmentConfig)
    with app.app_context():
        print("=" * 50)
        print("Initializing College Question Paper Generator")
        print("=" * 50)

        # Create database tables
        db.create_all()
        print("\nDatabase tables created.")

        print("\n--- Creating Admin User ---")
        init_admin()

        print("\n--- Creating Programs ---")
        init_programs()

        print("\n--- Creating Sample Data ---")
        init_sample_data()

        print("\n" + "=" * 50)
        print("Initialization Complete!")
        print("=" * 50)
        print("\nAdmin Login:")
        print("  Email: admin@college.edu")
        print("  Password: admin123")
        print("\nUser Login:")
        print("  Register at: /register")
        print("\nGenerate Paper:")
        print("  Go to: /paper/select-program")
        print("=" * 50)


if __name__ == "__main__":
    main()
