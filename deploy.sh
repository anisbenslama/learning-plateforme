#!/bin/bash

# Couleurs pour output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${GREEN}Démarrage du déploiement de la Learning Platform${NC}"

# Vérifier Docker et Docker Compose
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Docker n'est pas installé${NC}"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}Docker Compose n'est pas installé${NC}"
    exit 1
fi

# Créer les dossiers nécessaires
echo -e "${YELLOW}Création des dossiers nécessaires...${NC}"
mkdir -p infrastructure/{nginx/conf.d,postgres,mongodb,redis,minio,n8n/data}
mkdir -p services/{course-service,user-service,analytics-service,ai-tutor-service}/logs

# Donner les permissions
chmod -R 755 infrastructure/

# Build et démarrage des services
echo -e "${YELLOW}Build des images Docker...${NC}"
docker-compose build --parallel

echo -e "${YELLOW}Démarrage des services...${NC}"
docker-compose up -d

# Attendre que les services soient prêts
echo -e "${YELLOW}Attente du démarrage des services...${NC}"
sleep 10

# Vérifier l'état des services
echo -e "${YELLOW}Vérification de l'état des services:${NC}"
docker-compose ps

echo -e "${GREEN}Déploiement terminé!${NC}"
echo -e "Accès à la plateforme: http://localhost"
echo -e "Accès à n8n: http://localhost:5678 (admin/password)"
echo -e "Accès à MinIO Console: http://localhost:9001 (minioadmin/minioadmin)"
