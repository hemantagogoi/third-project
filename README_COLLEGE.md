# College Question Paper Generator

A Flask-based web application for generating question papers for colleges. Supports multiple programs (BA, BSc, BCom, etc.), departments, semesters, and subjects.

## Features

### For Admin
- Manage Programs (BA, BSc, BCom, BCA, BBA, etc.)
- Manage Departments within each program
- Manage Semesters within each department
- Manage Subjects within each semester
- Manage Units and Questions for each subject
- View all generated question papers

### For Users
- Step-by-step paper generation:
  1. Select Program (e.g., BA)
  2. Select Department
  3. Select Semester
  4. Select Subject
  5. Configure number of questions by marks (e.g., 4 one-mark questions, 3 two-mark questions)
- Preview paper before final generation
- Download generated papers as PDF
- View history of generated papers

## Setup Instructions

### Prerequisites
- Python 3.7+
- pip

### Installation

1. Clone or navigate to the project directory:
```bash
cd question-paper-generator-develop
```

2. Create and activate virtual environment:
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database and create sample data:
```bash
python init_college.py
```

This will:
- Create database tables
- Create admin user (admin@college.edu / admin123)
- Create sample programs (BA, BSc, BCom, BCA, BBA)
- Create sample departments and subjects for each program

### Running the Application

```bash
python app.py
```

The application will be available at: http://127.0.0.1:5000

## Usage Guide

### Admin Workflow

1. **Login as Admin**
   - URL: `/admin/login`
   - Email: `admin@college.edu`
   - Password: `admin123`

2. **Setup College Structure** (in order):
   - Create Programs (e.g., BA, BSc)
   - Create Departments for each program
   - Create Semesters for each department
   - Create Subjects for each semester
   - Create Units for each subject
   - Add Questions for each unit

3. **Manage Questions**:
   - Add questions with different marks (1, 2, 5, 10, etc.)
   - Set difficulty level (Easy, Medium, Hard)
   - Set cognitive level (Knowledge, Comprehension, Application)
   - Mark important questions

### User Workflow

1. **Register/Login**:
   - Register as a new user at `/register`
   - Or login at `/login`

2. **Generate Question Paper**:
   - Click "Generate Paper" or go to `/paper/select-program`
   - Step 1: Select Program (e.g., BA)
   - Step 2: Select Department (e.g., English)
   - Step 3: Select Semester (e.g., Semester 1)
   - Step 4: Select Subject (e.g., Introduction to English)
   - Step 5: Configure Paper:
     - Enter paper name, term, exam date, time limit
     - Specify number of questions for each mark type
     - Example: 4 questions of 1 mark, 3 questions of 2 marks, etc.

3. **Preview & Generate**:
   - Review the selected questions
   - Click "Generate & Save Paper"

4. **Download PDF**:
   - View your paper at `/paper/my-papers`
   - Click "Download PDF" to get the paper in PDF format

## Project Structure

```
question-paper-generator-develop/
├── app.py                    # Application entry point
├── init_college.py           # Database initialization script
├── requirements.txt          # Python dependencies
├── flaskapp/
│   ├── __init__.py          # App factory
│   ├── models.py            # Database models
│   ├── config.py            # Configuration
│   ├── blueprints/
│   │   ├── admin/           # Admin routes & templates
│   │   ├── paper_gen/       # Paper generation routes
│   │   ├── users/           # User authentication
│   │   ├── main/            # Main pages
│   │   ├── courses/         # (legacy)
│   │   ├── papers/          # (legacy)
│   │   ├── questions/       # (legacy)
│   │   └── errors/          # Error handlers
│   └── templates/
│       ├── admin/           # Admin templates
│       ├── paper_gen/        # Paper generation templates
│       └── ...              # Other templates
```

## Database Models

- **Admin**: College administrators who manage the system
- **Program**: Academic programs (BA, BSc, BCom, etc.)
- **Department**: Departments within programs
- **Semester**: Semesters within departments
- **Subject**: Subjects within semesters
- **Unit**: Units/Modules within subjects
- **Question**: Questions within units
- **Paper**: Generated question papers
- **User**: Teachers/Staff who generate papers

## Key URLs

| URL | Description |
|-----|-------------|
| `/` | Home page (redirects to paper generation if logged in) |
| `/register` | User registration |
| `/login` | User login |
| `/admin/login` | Admin login |
| `/admin/dashboard` | Admin dashboard |
| `/paper/select-program` | Start paper generation |
| `/paper/my-papers` | View generated papers |

## Configuration

Edit `flaskapp/config.py` to customize:
- Database settings
- Email settings
- Secret key
- Other application settings

## Notes

- The system randomly selects questions based on the requested mark distribution
- Make sure to add sufficient questions for each mark type before generating papers
- PDF generation requires `flask-weasyprint` and system dependencies

## License

This project is open source. See LICENSE file for details.
