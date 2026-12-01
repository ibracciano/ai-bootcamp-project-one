# 🚀 Démarrage rapide - Interface Chat IA

## 📋 Pré-requis

- Python 3.8+
- pip (gestionnaire de paquets Python)
- Un navigateur web moderne

## 🔧 Installation

### 1. Vérifier les dépendances
```bash
cd /home/ouattara/Bureau/bootcamp-ai/ai-bootcamp-project-one
pip install -r requirements.txt
```

### 2. Vérifier que FastAPI est installé
```bash
pip install fastapi uvicorn
```

## 🚀 Lancement de l'application

### Méthode 1: Directement avec Python
```bash
python app.py
```

### Méthode 2: Avec uvicorn
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

### Méthode 3: En arrière-plan (Linux/Mac)
```bash
python app.py &
# Pour arrêter:
kill %1
```

## 🌐 Accéder à l'interface

Une fois le serveur lancé, ouvrez votre navigateur:
```
http://localhost:8000
```

## 💬 Utilisation

### 1. Page d'accueil
- Vous verrez le message "Bienvenue! 👋"
- 3 actions rapides sont disponibles pour démarrer

### 2. Envoyer un message
1. Tapez votre message dans le champ en bas
2. Appuyez sur Entrée ou cliquez le bouton d'envoi
3. Attendez la réponse de l'IA

### 3. Voir l'historique
- Tous les messages restent visibles
- La conversation s'enroule automatiquement vers le bas
- Les messages s'animent lors de leur apparition

## 📁 Structure du projet

```
├── app.py                      # Backend FastAPI
├── templates/
│   └── index.html             # Interface HTML
├── static/
│   ├── css/
│   │   └── style.css          # Styles CSS complets
│   └── js/
│       └── chat.js            # Logique JavaScript
├── src/
│   ├── config.py              # Configuration
│   ├── models.py              # Modèles Pydantic
│   ├── security.py            # Sécurité
│   ├── rate_limiter.py        # Rate limiting
│   └── services/
│       └── llm_service.py     # Service LLM
└── requirements.txt           # Dépendances
```

## 🎨 Caractéristiques de l'interface

✅ Design moderne avec dégradés bleu-violet
✅ Animations fluides et élégantes
✅ Fully responsive (mobile, tablette, desktop)
✅ Messages utilisateur/IA différenciés
✅ Indicateur de chargement animé
✅ Actions rapides pré-configurées
✅ Auto-scroll vers les nouveaux messages
✅ Gestion complète des erreurs

## 🔗 Endpoints disponibles

| Méthode | URL | Description |
|---------|-----|-------------|
| GET | `/` | Page d'accueil |
| GET | `/static/*` | Fichiers statiques (CSS, JS) |
| POST | `/api/chat` | Envoyer un message de chat |

## 📊 Exemple d'appel API

### Requête
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Bonjour!", "temperature": 0.7}'
```

### Réponse
```json
{
  "answer": "Generated response for prompt: Bonjour!",
  "model": "gpt-3.5-turbo",
  "cached": false
}
```

## 🛠️ Troubleshooting

### Erreur: "Port 8000 already in use"
```bash
# Trouver le processus utilisant le port
lsof -i :8000
# Tuer le processus
kill -9 <PID>
```

### Erreur: "Module not found"
```bash
# Réinstaller les dépendances
pip install --upgrade -r requirements.txt
```

### L'interface ne charge pas le CSS/JS
1. Vérifiez que les fichiers existent:
   - `static/css/style.css`
   - `static/js/chat.js`
2. Redémarrez le serveur
3. Videz le cache du navigateur (Ctrl+Shift+Delete)

### Les réponses de l'IA ne s'affichent pas
1. Vérifiez que le backend reçoit les requêtes
2. Ouvrez la console du navigateur (F12)
3. Vérifiez qu'il n'y a pas d'erreurs JavaScript

## 🎯 Prochaines étapes

### Personnaliser l'interface
Voir [CUSTOMIZATION_GUIDE.md](./CUSTOMIZATION_GUIDE.md) pour:
- Changer les couleurs
- Modifier les animations
- Adapter les textes
- Ajuster les dimensions

### Documentation complète
- [INTERFACE_DOCUMENTATION.md](./INTERFACE_DOCUMENTATION.md) - Doc technique
- [INTERFACE_SUMMARY.md](./INTERFACE_SUMMARY.md) - Résumé des fichiers
- [COLORS_PALETTE.md](./COLORS_PALETTE.md) - Palette de couleurs

## 📞 Support

Pour des problèmes spécifiques:

1. **Vérifiez les logs** de la console du navigateur (F12)
2. **Vérifiez les logs** du serveur terminal
3. **Lisez la documentation** complète
4. **Testez avec curl** pour l'API

## 🎓 Concepts clés

### Frontend
- **HTML** : Structure de la page
- **CSS** : Styles avec dégradés modernes
- **JavaScript** : Logique du chat et communication avec le backend

### Backend
- **FastAPI** : Framework web asynchrone
- **Pydantic** : Validation des données
- **Uvicorn** : Serveur ASGI

### Flux de communication
```
User tape message
    ↓
JavaScript envoie POST /api/chat
    ↓
Backend reçoit et appelle LLM service
    ↓
LLM retourne la réponse
    ↓
Backend retourne JSON
    ↓
JavaScript affiche la réponse
```

## 📈 Performance

- **Temps de réponse** : ~2 secondes (simul. LLM)
- **Taille CSS** : ~8.8 KB (gzippé ~2.5 KB)
- **Taille JS** : ~4 KB (gzippé ~1.5 KB)
- **HTML** : ~3.3 KB
- **Total** : < 50 KB avec images

## 🔐 Sécurité

L'interface inclut:
- ✅ Validation des entrées
- ✅ Limitation de la taille des messages
- ✅ Rate limiting (configurable)
- ✅ Protection CORS (si nécessaire)

## 📝 Logs

Les conversations sont sauvegardées dans `chat_logs.txt`:
```json
{"message": "Bonjour!", "response": "Generated response..."}
```

---

**Créé le 2 Décembre 2026 | Interface Chat IA Moderne**

Pour plus de détails, consultez la documentation complète dans le dossier projet.
