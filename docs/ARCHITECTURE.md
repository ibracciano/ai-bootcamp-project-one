# 🏗️ Architecture - Interface Chat IA

## 📊 Architecture globale

```
┌─────────────────────────────────────────────────────────────┐
│                        NAVIGATEUR                           │
│  ┌───────────────────────────────────────────────────────┐  │
│  │                   HTML/DOM                            │  │
│  │  ┌─────────────────────────────────────────────────┐  │  │
│  │  │  <div class="container">                        │  │  │
│  │  │    <div class="header">                         │  │  │
│  │  │    <div class="chat-container">                │  │  │
│  │  │      <div class="messages">                    │  │  │
│  │  │      <div class="input-area">                 │  │  │
│  │  │  </div>                                        │  │  │
│  │  └─────────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────┐  │
│  │                 CSS (style.css)                       │  │
│  │  • Variables de couleurs (--primary-gradient, etc)   │  │
│  │  • Dégradés et animations                            │  │
│  │  • Media queries responsive                          │  │
│  │  • Variables:                                        │  │
│  │    - 469 lignes                                      │  │
│  │    - 8.7 KB                                          │  │
│  └───────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────┐  │
│  │               JavaScript (chat.js)                    │  │
│  │  • Event listeners (form, input)                     │  │
│  │  • Gestion des messages                              │  │
│  │  • Communication avec le backend                     │  │
│  │  • Animation et UI                                   │  │
│  │    - 136 lignes                                      │  │
│  │    - 4.0 KB                                          │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
            ↑                               ↓
            │      HTTP POST /api/chat      │
            │   {"message": "..."}          │
            └───────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                      BACKEND (FastAPI)                      │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ app.py                                              │   │
│  │  - GET / → index.html                              │   │
│  │  - POST /api/chat → ChatRequest → ChatResponse     │   │
│  │  - Mounts static files                             │   │
│  │  - 35 nouvelles lignes                             │   │
│  └─────────────────────────────────────────────────────┘   │
│                           ↓                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ src/services/llm_service.py                         │   │
│  │  - call_llm_with_retry(prompt)                     │   │
│  │  - stream_llm_response(prompt)                     │   │
│  │  - Simule un LLM avec 2s delay                     │   │
│  └─────────────────────────────────────────────────────┘   │
│                           ↓                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ src/models.py                                       │   │
│  │  - ChatRequest: message, temperature               │   │
│  │  - ChatResponse: answer, model, cached             │   │
│  └─────────────────────────────────────────────────────┘   │
│                           ↓                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ chat_logs.txt                                       │   │
│  │  - Logging JSON: {"message": "...", "response":".."}│   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
            ↑                               ↓
            │   JSON {"answer": "..."}      │
            └───────────────────────────────┘
```

## 🗂️ Structure des dossiers

```
ai-bootcamp-project-one/
├── templates/
│   └── index.html                  # Template Jinja2 (72 lignes)
│
├── static/
│   ├── css/
│   │   └── style.css              # Styles complets (469 lignes)
│   │
│   └── js/
│       └── chat.js                # Logique chat (136 lignes)
│
├── src/
│   ├── __init__.py
│   ├── config.py                  # Configuration
│   ├── models.py                  # Pydantic models
│   ├── security.py                # Auth
│   ├── rate_limiter.py            # Rate limiting
│   └── services/
│       ├── __init__.py
│       └── llm_service.py         # Service LLM
│
├── app.py                         # FastAPI app (mise à jour)
├── requirements.txt               # Dépendances
├── chat_logs.txt                 # Logs JSON
│
└── Documentation/
    ├── QUICK_START.md             # Démarrage rapide
    ├── INTERFACE_DOCUMENTATION.md # Doc complète
    ├── INTERFACE_SUMMARY.md       # Résumé
    ├── CUSTOMIZATION_GUIDE.md     # Personnalisation
    ├── COLORS_PALETTE.md          # Couleurs
    └── ARCHITECTURE.md            # Ce fichier
```

## 🔄 Flux de communication

### 1. Chargement de la page

```
1. Browser GET /
   ↓
2. FastAPI retourne templates/index.html
   ↓
3. HTML charge CSS et JS
   - <link href="/static/css/style.css">
   - <script src="/static/js/chat.js">
   ↓
4. Page rendue avec Jinja2 (app_name injecté)
   ↓
5. JavaScript prend en charge l'interactivité
```

### 2. Envoi d'un message

```
User tape message
   ↓
JavaScript: messageInput.value = "..."
   ↓
User clique "Envoyer" ou Enter
   ↓
JavaScript: sendMessage(event)
   ├─ Ajoute message user au DOM
   ├─ Affiche loading indicator
   ├─ Envoie POST /api/chat
   │
   ↓
FastAPI endpoint /api/chat
   ├─ Reçoit ChatRequest
   ├─ Appelle call_llm_with_retry()
   │
   ↓
llm_service.fake_llm_service()
   ├─ Simule traitement (2s)
   ├─ Retourne réponse
   │
   ↓
Backend crée ChatResponse
   ├─ answer: "Generated response..."
   ├─ model: "gpt-3.5-turbo"
   ├─ cached: false
   │
   ↓
Retourne JSON au frontend
   │
   ↓
JavaScript
   ├─ Reçoit réponse JSON
   ├─ Supprime loading indicator
   ├─ Ajoute message IA au DOM
   ├─ Scroll automatique vers bas
   │
   ↓
UI affiche message avec animation
```

### 3. Sauvegarde du log

```
À chaque réponse, le backend
   ↓
Appelle save_chat_log(message, response)
   ↓
Écrit en JSON dans chat_logs.txt
   │
   └─ Format: {"message": "...", "response": "..."}
```

## 📱 Responsive Design

```
Desktop (1200px+)
├─ Header: 100% width, 24px padding
├─ Chat: Flex layout, 70% width max pour messages
├─ Messages user: Right-aligned
├─ Messages IA: Left-aligned
└─ Input: 100% width du container

Tablet (768px-1199px)
├─ Header: 16px padding
├─ Chat: Adaptation progressive
├─ Messages: 90% width max
└─ Input: Ajusté à l'espace

Mobile (480px-767px)
├─ Header: Stacked vertical
├─ Chat: 12px padding
├─ Messages: 95% width
├─ Input: Compact
└─ Font-size: Réduite pour lisibilité

Petit mobile (<480px)
├─ Tout serré et compact
├─ Logo: 36px
├─ Font: 13-14px
├─ Padding: Minimal
└─ Scroll optimisé
```

## 🎨 Architecture du CSS

### Variables de base

```css
:root {
  /* Gradients */
  --primary-gradient: ... (bleu-violet)
  --secondary-gradient: ... (rose-rouge)
  --accent-gradient: ... (cyan)
  
  /* Couleurs */
  --dark-bg: #0f172a
  --text-primary: #1e293b
  --text-secondary: #64748b
  
  /* Effets */
  --shadow: ...
  --shadow-lg: ...
}
```

### Structure CSS

```
1. Reset global (* {margin: 0; ...})
2. Variables CSS (:root {})
3. Base (html, body, .container)
4. Header (.header)
5. Chat Container (.chat-container)
6. Messages (.message, .message-content)
7. Input (.input-area, .message-input)
8. Buttons (.send-button)
9. Animations (@keyframes)
10. Media queries (@media)
```

## ⚡ Optimisations de performance

### Frontend
- ✅ Pas de frameworks (HTML/CSS/JS vanille)
- ✅ Animations GPU-accélérées (transform, opacity)
- ✅ CSS minifiable (~2.5 KB compressé)
- ✅ JS minifiable (~1.5 KB compressé)
- ✅ Images en SVG (inline, zéro requête)

### Backend
- ✅ FastAPI (très performant)
- ✅ Async/await pour concurrence
- ✅ Logging asynchrone
- ✅ Pas de base de données (logs en fichier)

### Réseau
- ✅ Peu de requêtes (1 HTML + 1 CSS + 1 JS + 1+ API)
- ✅ Réutilisation des connexions HTTP/2
- ✅ Compression GZIP possible

## 🔐 Flux de sécurité

```
Navigateur
   ↓
Validation JavaScript
├─ message.trim() !== ""
├─ Longueur max vérifiée
└─ Format valide
   ↓
Envoi POST /api/chat
   ↓
Backend Pydantic
├─ ChatRequest validation
├─ min_length: 1
├─ max_length: 500
└─ type: str
   ↓
Rate limiting
├─ check_rate_limit()
└─ Anti-spam
   ↓
LLM Service
├─ Traitement sécurisé
└─ Pas d'injection
   ↓
Réponse JSON
├─ Schéma validé
├─ ChatResponse
└─ Sérialisation sécurisée
   ↓
Frontend
└─ textContent (pas innerHTML)
   └─ Pas de XSS
```

## 🎯 Interactions JavaScript

### Event Listeners

```javascript
// 1. Form submission
chatForm.addEventListener('submit', sendMessage);

// 2. Keyboard
messageInput.addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

// 3. Quick actions
element.onclick = () => quickMessage(text);

// 4. Auto-load on page load
document.addEventListener('DOMContentLoaded', () => {
  messageInput.focus();
});
```

### DOM Manipulation

```javascript
// 1. Créer un message
const messageDiv = document.createElement('div');
messageDiv.className = 'message user';

// 2. Ajouter au DOM
messagesContainer.appendChild(messageDiv);

// 3. Scroll automatique
messagesContainer.scrollTop = scrollHeight;

// 4. Animations CSS (gérées par classes)
messageDiv.className = 'message';  // Trigger animation
```

## 📡 API Endpoints

### GET /
```
Retour: HTML (index.html rendu)
Params: Aucun
Headers: Accept: text/html
Statut: 200
```

### POST /api/chat
```
Entrée:
  Content-Type: application/json
  {
    "message": "Bonjour!",
    "temperature": 0.7
  }

Sortie:
  {
    "answer": "Generated response...",
    "model": "gpt-3.5-turbo",
    "cached": false
  }

Erreurs:
  400: Validation échouée
  429: Rate limit dépassé
  500: Erreur serveur
```

## 🧪 Points de test

### Frontend
- [ ] HTML charge correctement
- [ ] CSS charge et applique styles
- [ ] JS charge sans erreurs (console)
- [ ] Animations fluides
- [ ] Responsive sur 3 tailles

### Backend
- [ ] Endpoint / retourne HTML
- [ ] Endpoint /api/chat accepte POST
- [ ] Validation Pydantic fonctionne
- [ ] LLM service retourne réponse
- [ ] Logs s'écrivent correctement

### Intégration
- [ ] Message s'envoie au backend
- [ ] Réponse s'affiche
- [ ] Loading indicator apparaît
- [ ] Pas d'erreurs console
- [ ] Auto-scroll fonctionne

## 🚀 Déploiement

### Local Development
```bash
python app.py
# ou
uvicorn app:app --reload
```

### Production
```bash
gunicorn app:app -w 4 -k uvicorn.workers.UvicornWorker
# ou
docker run -p 8000:8000 app:latest
```

## 📊 Statistiques de performance

```
Métriques de base:
- Taille page: ~15 KB (non compressé)
- Taille CSS: 8.7 KB
- Taille JS: 4.0 KB
- Taille HTML: 3.3 KB

Avec compression GZIP:
- CSS: ~2.5 KB
- JS: ~1.5 KB
- HTML: ~1.2 KB
- Total: ~5.2 KB

Temps de chargement estimé:
- Réseau 3G: 1.5 secondes
- Réseau 4G: 300ms
- Réseau Fibre: 50ms
```

---

**Créé le 2 Décembre 2026 | Architecture Interface Chat IA**
