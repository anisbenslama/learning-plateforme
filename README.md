# Learning Platform 🎓

Une plateforme d'apprentissage moderne avec infrastructure Dockerisée.

## 🚀 Architecture du projet

learning-plateforme/
├── frontend/ # Application frontend (React/Next.js)
│ └── learning-portal/
├── services/ # Microservices backend (Python/Node.js)
├── infrastructure/ # Configuration d'infrastructure
│ └── nginx/ # Reverse proxy et gestion SSL
├── diagrams/ # Schémas d'architecture
├── deploy.sh # Script de déploiement automatisé
├── monitoring.sh # Scripts de monitoring
├── docker-compose.yml # Orchestration des conteneurs
└── .gitignore


## 🛠️ Technologies utilisées

- **Frontend** : JavaScript/TypeScript, CSS
- **Backend** : Python, Node.js
- **Conteneurisation** : Docker, Docker Compose
- **Serveur Web** : Nginx
- **Scripting** : Shell (Bash)

## 📋 Prérequis

- Docker & Docker Compose
- Node.js (pour le développement local)
- Python 3.9+ (pour les services backend)

## 🏁 Démarrage rapide

### 1. Cloner le dépôt
```bash
git clone https://github.com/anisbenslama/learning-plateforme.git
cd learning-plateforme

### 2. Lancer avec Docker Compose
docker-compose up -d

### 3. Accéder à l'application
Frontend : http://localhost:3000

API Backend : http://localhost:8000

🔧 Développement local
Frontend
cd frontend/learning-portal
npm install
npm run dev

### Services Python :
cd services/[service-name]
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate
pip install -r requirements.txt
python app.py


👤 Auteur
Anis Benslama

GitHub : @anisbenslama
