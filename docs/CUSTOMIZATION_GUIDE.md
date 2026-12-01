# 🎨 Guide de personnalisation - Interface Chat

Ce guide vous montre comment personnaliser l'interface selon vos besoins.

## 🌈 Changer les couleurs

Modifiez les variables CSS dans `static/css/style.css`:

### Exemple 1: Theme vert-bleu
```css
:root {
    --primary-gradient: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
    --secondary-gradient: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
    --accent-gradient: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
}
```

### Exemple 2: Theme rose-orange
```css
:root {
    --primary-gradient: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
    --secondary-gradient: linear-gradient(135deg, #ffa500 0%, #ff6b6b 100%);
    --accent-gradient: linear-gradient(135deg, #ffb347 0%, #ffa500 100%);
}
```

### Exemple 3: Theme noir-blanc (High contrast)
```css
:root {
    --primary-gradient: linear-gradient(135deg, #000000 0%, #333333 100%);
    --secondary-gradient: linear-gradient(135deg, #ffffff 0%, #cccccc 100%);
    --accent-gradient: linear-gradient(135deg, #666666 0%, #333333 100%);
    --dark-bg: #ffffff;
    --text-primary: #000000;
    --text-secondary: #333333;
}
```

## 📝 Changer le texte

### Modifier le nom de l'application
Dans `app.py`, modifiez:
```python
app = FastAPI(
    title="Mon Chatbot IA",  # ← Changez le nom ici
    description="Description personnalisée",
    version="1.0.0"
)
```

### Modifier le message de bienvenue
Dans `templates/index.html`, changez:
```html
<h2>Bienvenue! 👋</h2>
<p>Posez-moi n'importe quelle question...</p>
```

### Changer les actions rapides
```html
<button class="quick-action" onclick="quickMessage('Votre texte ici')">
    😀 Votre label
</button>
```

## 🎯 Modifier les animations

### Ralentir l'animation des messages
Modifiez la durée dans `style.css`:
```css
/* De 0.3s à 0.5s */
.message {
    animation: slideIn 0.5s ease-out;
}
```

### Augmenter la durée du logo flottant
```css
.logo-icon {
    animation: float 5s ease-in-out infinite;  /* De 3s à 5s */
}
```

### Modifier l'animation de chargement
```css
@keyframes pulse {
    0%, 100% { opacity: 0.3; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.5); }  /* Scale 1.2 → 1.5 */
}
```

## 📱 Ajuster les dimensions

### Augmenter la taille des messages
```css
.message-content {
    max-width: 80%;  /* De 70% à 80% */
    padding: 16px 20px;  /* De 14px 18px */
    font-size: 16px;  /* Ajouter si souhaité */
}
```

### Modifier la hauteur du header
```css
.header {
    padding: 32px 40px;  /* De 24px 32px */
}
```

### Changer la taille de l'icone logo
```css
.logo-icon {
    width: 56px;  /* De 44px */
    height: 56px;  /* De 44px */
}
```

## 🔤 Modifier les polices

### Utiliser une autre police
```css
html, body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    /* Ou */
    font-family: 'Inter', 'Poppins', 'Roboto', sans-serif;
}
```

### Modifier la taille des textes
```css
.logo h1 {
    font-size: 32px;  /* De 28px */
}

.welcome-message h2 {
    font-size: 32px;  /* De 28px */
}
```

## 🛠️ Ajouter une barre de défilement visible

Modifiez le scrollbar:
```css
.messages::-webkit-scrollbar {
    width: 12px;  /* De 8px */
}

.messages::-webkit-scrollbar-thumb {
    background: rgba(102, 126, 234, 0.6);  /* Fait de couleur plus visible */
    border-radius: 6px;
}
```

## 🎨 Ajouter une image de fond

```css
.container {
    background: url('/static/background.png') center/cover fixed;
    /* Ou un dégradé */
    background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f5576c 100%);
}
```

## 💬 Changer le style des messages utilisateur

### Messages avec coins arrondis différents
```css
.message.user .message-content {
    border-radius: 20px 4px 20px 20px;  /* ← changez ici */
}
```

### Messages avec bordure au lieu de dégradé
```css
.message.user .message-content {
    background: transparent;
    border: 2px solid #667eea;
    color: #667eea;
}
```

## 🔘 Modifier le bouton d'envoi

### Changer le style du bouton
```css
.send-button {
    background: solid #667eea;  /* Au lieu du gradient */
    border-radius: 20px;  /* Plus arrondi */
    padding: 12px 24px;  /* Plus grand */
}
```

### Ajouter du texte au bouton au lieu d'une icone
Dans `index.html`:
```html
<button type="submit" class="send-button">
    Envoyer
</button>
```

Et modifier le CSS:
```css
.send-button {
    display: flex;  /* Gardez flex pour l'alignement */
    padding: 10px 20px;
    font-size: 14px;
    font-weight: 600;
}

.send-button svg {
    display: none;  /* Cachez l'icone SVG */
}
```

## 🌙 Implémenter un mode clair/sombre

Ajoutez dans `static/js/chat.js`:
```javascript
// Toggle light/dark mode
function toggleDarkMode() {
    document.body.classList.toggle('light-mode');
    localStorage.setItem('darkMode', document.body.classList.contains('light-mode') ? 'false' : 'true');
}

// Load saved preference
if (localStorage.getItem('darkMode') === 'false') {
    document.body.classList.add('light-mode');
}
```

Et ajoutez dans le CSS:
```css
body.light-mode {
    --dark-bg: #ffffff;
    --text-primary: #0f172a;
    --text-secondary: #64748b;
}
```

## 🔗 Connecter à un vrai LLM

Modifiez `src/services/llm_service.py`:
```python
# Au lieu de fake_llm_service, appel OpenAI API
import openai

async def call_llm_with_retry(prompt: str, retries: int = 3) -> str:
    response = await openai.ChatCompletion.acreate(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
```

## 📊 Changer le layout

### Faire une interface côte à côte (chat + historique)
```css
.container {
    display: grid;
    grid-template-columns: 1fr 300px;  /* Chat + sidebar */
}

.sidebar {
    border-left: 1px solid var(--border-color);
    padding: 20px;
    overflow-y: auto;
}
```

### Faire une interface en 3 colonnes
```css
.container {
    display: grid;
    grid-template-columns: 250px 1fr 300px;
    /* Sidebar | Chat | Panel info */
}
```

## 🎯 Exemples de thèmes prêts à l'emploi

### Theme minimal blanc
Utilisez `style.css` mais remplacez:
```css
:root {
    --primary-gradient: linear-gradient(135deg, #333333 0%, #666666 100%);
    --dark-bg: #ffffff;
    --text-primary: #000000;
}
```

### Theme neon
```css
:root {
    --primary-gradient: linear-gradient(135deg, #00ff00 0%, #00ffff 100%);
    --secondary-gradient: linear-gradient(135deg, #ff00ff 0%, #00ff00 100%);
    --dark-bg: #000000;
    --text-primary: #00ff00;
}
```

### Theme sunset
```css
:root {
    --primary-gradient: linear-gradient(135deg, #ff6b35 0%, #ffa500 100%);
    --secondary-gradient: linear-gradient(135deg, #ff4757 0%, #ff6b35 100%);
    --accent-gradient: linear-gradient(135deg, #ffa500 0%, #ffbe0b 100%);
}
```

## 🔊 Ajouter des notifications sonores

Ajoutez dans `static/js/chat.js`:
```javascript
function playNotificationSound() {
    const audio = new Audio('/static/notification.mp3');
    audio.play().catch(err => console.log('Audio not available:', err));
}

// Appellez après addMessage pour IA
playNotificationSound();
```

## 📱 Optimiser pour mobile

### Réduire le padding sur mobile
```css
@media (max-width: 480px) {
    .header {
        padding: 8px;  /* Au lieu de 12px */
    }
    
    .chat-container {
        padding: 8px;
    }
}
```

## ✨ Trucs & astuces

1. **Utilisez le DevTools** pour prévisualiser les changements en temps réel
2. **Testez sur mobile** avec F12 → Device Mode
3. **Gardez les performances** : Évitez trop d'animations
4. **Testez les contrastes** pour l'accessibilité
5. **Utilisez les variables CSS** pour maintenir la cohérence

## 📚 Ressources

- [MDN CSS Reference](https://developer.mozilla.org/en-US/docs/Web/CSS)
- [CSS Gradients](https://www.colorgradient.io/)
- [Easings](https://easings.net/)
- [Color Palettes](https://coolors.co/)

---
N'hésitez pas à expérimenter et à créer votre propre style! 🎨
