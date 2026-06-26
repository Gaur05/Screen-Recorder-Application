# 🎥 Screen Recorder Application

A desktop-based screen recording application built using **Python** that allows users to record their screen, automatically split recordings into chunks, generate metadata, and store recording information in PostgreSQL.

This project demonstrates desktop application development, multithreading, video processing, database integration, and Python application packaging.

---

## 🚀 Features

✅ Start and stop screen recording  
✅ Records screen in background without freezing UI  
✅ Automatically splits recordings into fixed-duration video files  
✅ Generates video metadata  
- File name
- File path
- Duration
- FPS
- Resolution
- File size
- Status

✅ Stores recording metadata in PostgreSQL database  
✅ Error logging support  
✅ Standalone executable build using PyInstaller  

---

# 🖥️ Application Preview

(Add screenshots here)

Example:

```
Screen Recorder UI

[ Start ]   [ Stop ]

Status: Recording...
```

---

# 🏗️ Project Structure

```
Screen_Record/

│
├── ui.py                  # Main UI and application entry point
├── recorder.py            # Screen recording engine logic
├── db.py                  # PostgreSQL database operations
├── utils.py               # Utility functions
├── main.py                # Testing file
│
├── recordings/            # Generated video files
│
├── myenv/                 # Virtual environment
│
└── log.txt                # Application error logs
```

---

# 🛠️ Tech Stack

## Programming Language
- Python

## GUI
- Tkinter

## Screen Recording
- MSS
- OpenCV

## Video Processing
- OpenCV

## Database
- PostgreSQL
- Psycopg2

## Packaging
- PyInstaller

---

# ⚙️ How It Works

1. User launches the application.

2. Clicks **Start Recording**.

3. Application starts capturing the screen in a separate thread.

4. Recorded video files are saved inside:

```
recordings/
```

5. After each recording chunk:
- Metadata is extracted
- Data is stored in PostgreSQL

6. User can stop recording using the Stop button.

---

# 🗄️ Database Setup

Create database:

```sql
CREATE DATABASE screen_record;
```

Create table:

```sql
CREATE TABLE recordings (

    id SERIAL PRIMARY KEY,

    file_name VARCHAR(255),

    file_path TEXT,

    duration FLOAT,

    fps INTEGER,

    resolution VARCHAR(50),

    file_size BIGINT,

    status VARCHAR(50),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);
```

---

# ▶️ Run Project Locally

Clone repository:

```bash
git clone <repository-url>
```

Go to project directory:

```bash
cd Screen_Record
```

Create virtual environment:

```bash
python3 -m venv myenv
```

Activate environment:

Mac/Linux:

```bash
source myenv/bin/activate
```

Windows:

```bash
myenv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run application:

```bash
python ui.py
```

---

# 📦 Build Executable

Create standalone application:

```bash
pyinstaller --onefile --windowed ui.py
```

Executable will be generated inside:

```
dist/
```

Run:

```
dist/ui
```

---

# 🔐 Database Configuration

Update PostgreSQL credentials in:

```
db.py
```

Example:

```python
host="localhost"
database="screen_record"
user="postgres"
password="your_password"
```

---

# 📌 Future Improvements

- Cloud storage integration
- Video compression
- User authentication
- Recording scheduling
- Cross-platform installer
- Better UI design

---

# 🌍 Scope of Application

This Screen Recorder application can be used in multiple real-world scenarios where continuous screen capturing and recording management is required.

## 1. Software Demonstrations & Tutorials
- Recording product demos
- Creating technical tutorials
- Capturing development workflows
- Creating training videos

## 2. Remote Work & Monitoring
- Recording important online sessions
- Maintaining activity records
- Capturing remote assistance sessions

## 3. Education & Learning
- Recording online classes
- Creating educational content
- Saving lecture demonstrations

## 4. Bug Reporting & Software Testing
- Recording application bugs
- Capturing UI issues
- Helping developers reproduce errors

## 5. Professional Use Cases
- Recording client demonstrations
- Creating documentation videos
- Maintaining project evidence and reports

## 6. Future Enterprise Scope
The application can be extended into an enterprise-level screen recording solution with:

- Cloud video storage
- User authentication
- Role-based access control
- Automated video upload
- Recording scheduling
- Video analytics
- Compression and optimization
- Multi-user management

This project provides a foundation for building a scalable screen recording and video management platform.

---

# 👨‍💻 Developer

**Akshat Gaur**

Python Developer | Computer Vision | Backend Development