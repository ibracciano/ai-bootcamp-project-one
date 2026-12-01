# Build-a-Production-Ready-Streaming-LLM-API

Un projet FastAPI pour débutants qui montre comment une simple API d'IA peut devenir plus proche d'un usage en production.

## Concepts abordés

- FastAPI
- Templates Jinja2
- HTML + CSS + un peu de JavaScript
- Validation avec Pydantic
- Authentification par clé d'API
- Limitation de débit (rate limiting)
- Charges de travail IA asynchrones
- Structure de nouvelles tentatives (retry)
- Protection par délai d'expiration (timeout)
- Journalisation en arrière-plan
- Idempotence
- Streaming SSE
- Configuration par variables d'environnement

> Le LLM est simulé, vous n'avez donc pas besoin d'une clé d'API payante.

---

## Structure du projet

```text
production_streaming_llm_api/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── models.py
│   ├── security.py
│   ├── rate_limiter.py
│   └── services/
│       ├── __init__.py
│       └── llm_service.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── app.js
│
├── app.py
├── chat_logs.txt
├── requirements.txt
└── README.md
```

---

## Étape 1 : Ouvrir le projet

Ouvrez le dossier dans Visual Studio Code.

---

## Étape 2 : Créer l'environnement virtuel

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python -m venv venv
source venv/bin/activate
```

---

## Étape 3 : Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## Étape 4 : Créer le fichier `.env`

Copiez `.env.example` vers `.env`.

### Invite de commandes Windows

```bash
copy .env.example .env
```

### macOS/Linux

```bash
cp .env.example .env
```

La clé d'API de démonstration par défaut est :

```text
course-secret
```

---

## Étape 5 : Lancer l'application

```bash
uvicorn app:app --reload
```

Ouvrez l'interface web :

```text
http://127.0.0.1:8000
```

Ouvrez Swagger :

```text
http://127.0.0.1:8000/docs
```

---

## Étape 6 : Utiliser l'interface web

Clé d'API :

```text
course-secret
```

Exemple de question :

```text
Explain RAG in simple words
```

Cliquez sur :

```text
Normal Response
```

ou sur :

```text
Stream Response
```

---

## Modèle mental pour débutants

```text
Navigateur
   ↓
FastAPI
   ↓
Authentification par clé d'API
   ↓
Limitation de débit
   ↓
Validation Pydantic
   ↓
Retry + Timeout
   ↓
Faux LLM
   ↓
Réponse normale OU réponse en streaming

+ Journalisation en arrière-plan
+ Idempotence
+ Configuration par variables d'environnement
```

---

## Remarque importante sur la production

Ce projet conserve volontairement deux fonctionnalités en mémoire :

- La limitation de débit
- L'idempotence

Cela rend le code plus facile à comprendre.

Dans une véritable application de production distribuée, ces deux éléments utiliseraient normalement un stockage partagé comme Redis ou une base de données.

---

## Remplacer le faux LLM plus tard

Une fois que vous avez compris l'architecture, remplacez les fonctions du fichier :

```text
src/services/llm_service.py
```

par un véritable fournisseur de modèle (OpenAI, Anthropic, etc.).

Le reste de la structure du projet peut rester presque identique.