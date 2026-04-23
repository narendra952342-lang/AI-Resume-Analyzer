import mysql.connector
from datetime import datetime

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bitu@123",
    database="resume_analyzer_db"
)

cursor = connection.cursor()

try:
    # Create users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        email VARCHAR(255) UNIQUE NOT NULL,
        password_hash VARCHAR(255) NOT NULL,
        full_name VARCHAR(255) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        INDEX idx_email (email)
    )
    """)
    print("✓ Users table created/verified")
    
    # Create job_roles table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS job_roles (
        id INT AUTO_INCREMENT PRIMARY KEY,
        role_name VARCHAR(255) UNIQUE NOT NULL,
        required_skills TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    print("✓ Job roles table created/verified")
    
    # Insert sample job roles if table is empty
    cursor.execute("SELECT COUNT(*) FROM job_roles")
    if cursor.fetchone()[0] == 0:
        sample_roles = [
            ("Data Scientist", "Python, Machine Learning, SQL, Pandas, Scikit-learn, Statistics, Deep Learning, TensorFlow"),
            ("Full Stack Developer", "JavaScript, React, Node.js, SQL, HTML, CSS, Git, REST API, MongoDB"),
            ("DevOps Engineer", "Docker, Kubernetes, Linux, AWS, CI/CD, Jenkins, Terraform, Python, Git"),
            ("Frontend Developer", "JavaScript, React, Vue.js, TypeScript, HTML, CSS, Webpack, Redux, REST API"),
            ("Backend Developer", "Python, Java, Node.js, SQL, REST API, Microservices, Docker, Git, PostgreSQL"),
            ("Cloud Architect", "AWS, Azure, GCP, Kubernetes, Docker, Terraform, Security, Networking"),
            ("AI/ML Engineer", "Python, TensorFlow, PyTorch, Machine Learning, Deep Learning, NLP, Computer Vision, Statistics"),
            ("Java Developer", "Java, Spring Boot, Microservices, SQL, REST API, Docker, Kubernetes, Git"),
            ("Python Developer", "Python, Django, Flask, SQLAlchemy, REST API, Git, PostgreSQL, MySQL"),
            ("QA Engineer", "Testing, Selenium, Automation, Python, Java, SQL, JIRA, Git")
        ]
        
        for role_name, skills in sample_roles:
            try:
                cursor.execute(
                    "INSERT INTO job_roles (role_name, required_skills) VALUES (%s, %s)",
                    (role_name, skills)
                )
            except:
                pass  # Skip if role already exists
        
        print("✓ Sample job roles inserted")
    
    # Create resumes table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resumes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT,
        file_name VARCHAR(255) NOT NULL,
        match_score FLOAT DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """)
    print("✓ Resumes table created/verified")
    
    # Create feedback table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS feedback (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT,
        resume_score FLOAT DEFAULT 0,
        user_rating INT DEFAULT 0,
        user_comment TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """)
    print("✓ Feedback table created/verified")
    
    # Check if resumes table exists and add user_id column (for backwards compatibility)
    cursor.execute("SHOW TABLES LIKE 'resumes'")
    if cursor.fetchone():
        try:
            cursor.execute("ALTER TABLE resumes ADD COLUMN user_id INT")
            print("✓ Added user_id column to resumes table")
        except:
            print("✓ user_id column already exists in resumes table")
        
        try:
            cursor.execute("ALTER TABLE resumes ADD FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE")
            print("✓ Added foreign key to resumes table")
        except:
            print("✓ Foreign key already exists in resumes table")
    
    # Check if feedback table exists and add user_id column
    cursor.execute("SHOW TABLES LIKE 'feedback'")
    if cursor.fetchone():
        try:
            cursor.execute("ALTER TABLE feedback ADD COLUMN user_id INT")
            print("✓ Added user_id column to feedback table")
        except:
            print("✓ user_id column already exists in feedback table")
        
        try:
            cursor.execute("ALTER TABLE feedback ADD FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE")
            print("✓ Added foreign key to feedback table")
        except:
            print("✓ Foreign key already exists in feedback table")
    
    connection.commit()
    print("\n✅ Database initialized successfully!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    connection.rollback()
finally:
    cursor.close()
    connection.close()
