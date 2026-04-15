# Sequence Diagram: Inscription et Accès au Cours
Apprenant -> Learning Portal: S'inscrire
Learning Portal -> User Service: POST /api/auth/register
User Service -> MongoDB: Sauvegarder utilisateur
MongoDB --> User Service: User created
User Service --> Learning Portal: Token JWT
Learning Portal --> Apprenant: Redirection vers dashboard

Apprenant -> Learning Portal: Choisir cours
Learning Portal -> Course Service: GET /courses/{id}
Course Service -> PostgreSQL: Récupérer cours
PostgreSQL --> Course Service: Course data
Course Service --> Learning Portal: Course details
Learning Portal --> Apprenant: Afficher cours

Apprenant -> AI Tutor: Poser question
AI Tutor -> Redis: Vérifier cache
Redis --> AI Tutor: Cache miss
AI Tutor -> LLM: Générer réponse
LLM --> AI Tutor: Réponse IA
AI Tutor -> Redis: Mettre en cache
AI Tutor --> Apprenant: Réponse contextuelle

Apprenant -> Learning Portal: Soumettre feedback
Learning Portal -> n8n Webhook: POST /webhook/feedback
n8n -> AI Service: Analyser feedback
AI Service --> n8n: Feedback analysis
n8n -> PostgreSQL: Stocker feedback
n8n -> Email: Notification admin
