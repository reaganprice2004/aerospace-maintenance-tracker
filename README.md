# Aerospace Maintenance Tracker

A full-stack web platform for tracking aircraft maintenance schedules, flight logs, and utilization analytics.

**Tech Stack:** FastAPI • PostgreSQL • React • JWT Authentication • AWS S3 • Docker

## 🚀 Features
- Role-based access for pilots, engineers, and administrators  
- Track aircraft, maintenance schedules, and flight logs  
- Upload and store maintenance reports in AWS S3  
- RESTful FastAPI backend with PostgreSQL ORM models  
- Responsive React frontend with dashboards and analytics  
- Secure JWT-based authentication  
- Dockerized for easy deployment

## 🧭 Project Structure
```
aerospace_maintenance_tracker/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── auth.py
│   │   ├── schemas.py
│   │   └── routers/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── package.json
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/
│   │   │   ├── Dashboard.jsx
│   │   │   └── Login.jsx
│   └── Dockerfile
├── infra/
│   ├── docker-compose.yml
│   └── aws_deploy.md
└── .github/workflows/ci.yml
```

## ⚙️ Quick Start
### 1️⃣ Backend Setup
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 2️⃣ Frontend Setup
```bash
cd frontend
npm install
npm start
```

### 3️⃣ Docker Compose
```bash
cd infra
docker-compose up --build
```

### 4️⃣ Environment Variables
Create a `.env` file under `backend/` with:
```
DATABASE_URL=postgresql://user:password@db:5432/maintenance
SECRET_KEY=replace-with-secure-key
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
AWS_BUCKET_NAME=your-bucket
```

## 🧪 Testing (CI/CD)
GitHub Actions runs automatic linting and dependency checks on every push.

## 🛫 Deployment
- Use `aws_deploy.md` for setup instructions on AWS EC2 or ECS.
- Use Docker Compose for local or staging environments.

## 📈 Future Enhancements
- Maintenance forecast model based on flight hours
- Real-time notifications for due maintenance
- Integration with flight sensors for live performance monitoring

---
© 2025 Reagan Price. All rights reserved.
