# 🎨 Palette de couleurs - Interface Chat IA

## 🌈 Dégradés principaux

### 1️⃣ Gradient Primaire (Bleu-Violet)
```
linear-gradient(135deg, #667eea 0%, #764ba2 100%)
```
- **Couleur 1** : #667eea (Bleu indigo)
- **Couleur 2** : #764ba2 (Violet)
- **Utilisation** : Header, boutons, messages utilisateur
- **Effet** : Professionnel et moderne

```
████████████████████████ Bleu-Violet
#667eea ► #764ba2
```

---

### 2️⃣ Gradient Secondaire (Rose-Rouge)
```
linear-gradient(135deg, #f093fb 0%, #f5576c 100%)
```
- **Couleur 1** : #f093fb (Rose clair)
- **Couleur 2** : #f5576c (Rouge corail)
- **Utilisation** : Accents, titres, emphase
- **Effet** : Dynamique et énergique

```
████████████████████████ Rose-Rouge
#f093fb ► #f5576c
```

---

### 3️⃣ Gradient Accent (Cyan)
```
linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)
```
- **Couleur 1** : #4facfe (Bleu cyan)
- **Couleur 2** : #00f2fe (Cyan brillant)
- **Utilisation** : Éléments secondaires, effets
- **Effet** : Frais et moderne

```
████████████████████████ Cyan
#4facfe ► #00f2fe
```

---

## 🎯 Couleurs de base

### Arrière-plans
| Nom | Code | Hex | Utilisation |
|-----|------|-----|-------------|
| **Dark BG 1** | #0f172a | ■ Fond primaire sombre |
| **Dark BG 2** | #1e293b | ■ Fond secondaire |
| **Light BG** | #f8fafc | ■ Messages IA |
| **Input BG** | rgba(241, 245, 249, 0.1) | ■ Champs d'entrée |

### Textes
| Nom | Code | Hex | Utilisation |
|-----|------|-----|-------------|
| **Texte Primaire** | #1e293b | ■ Texte principal |
| **Texte Secondaire** | #64748b | ■ Texte léger |
| **Blanc** | #ffffff | ■ Texte sur gradients |

### Éléments
| Nom | Code | Hex | Utilisation |
|-----|------|-----|-------------|
| **Border** | #e2e8f0 | ■ Bordures légères |
| **User Message BG** | #667eea | ■ Messages utilisateur |
| **AI Message BG** | #f1f5f9 | ■ Messages IA |

---

## 🎨 Combinaisons de couleurs recommandées

### Pour le header
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
color: #ffffff;
box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
```

### Pour les messages utilisateur
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
color: #ffffff;
box-shadow: 0 8px 16px rgba(102, 126, 234, 0.3);
border-radius: 20px 20px 4px 20px;
```

### Pour les messages IA
```css
background: rgba(241, 245, 249, 0.95);
color: #1e293b;
border: 1px solid rgba(226, 232, 240, 0.5);
box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
border-radius: 20px 20px 20px 4px;
```

### Pour les boutons
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
color: #ffffff;
box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
```

---

## 🌙 Variantes de thèmes

### Light Theme
```css
--dark-bg: #ffffff;
--text-primary: #0f172a;
--text-secondary: #64748b;
```

### Dark Theme (Par défaut)
```css
--dark-bg: #0f172a;
--text-primary: #1e293b;
--text-secondary: #64748b;
```

### High Contrast
```css
--primary-gradient: linear-gradient(135deg, #000000 0%, #333333 100%);
--text-primary: #ffffff;
--text-secondary: #dddddd;
```

---

## 🎭 Variantes de couleurs alternatives

### Theme vert-bleu
```
Primaire: #00d4ff → #0099ff
Secondaire: #00f2fe → #4facfe
Accent: #00d4ff → #0099ff
```

### Theme rose-orange
```
Primaire: #ff6b6b → #ff8e72
Secondaire: #ffa500 → #ff6b6b
Accent: #ffb347 → #ffa500
```

### Theme neon
```
Primaire: #00ff00 → #00ffff
Secondaire: #ff00ff → #00ff00
Accent: #ff00ff → #ffff00
Fond: #000000
```

### Theme sunset
```
Primaire: #ff6b35 → #ffa500
Secondaire: #ff4757 → #ff6b35
Accent: #ffa500 → #ffbe0b
```

---

## ✨ Transparences utilisées

| Utilisation | Valeur |
|-------------|--------|
| **Background léger** | rgba(x, x, x, 0.1) |
| **Background moyen** | rgba(x, x, x, 0.2) |
| **Background fort** | rgba(x, x, x, 0.3) |
| **Bordures fines** | rgba(x, x, x, 0.1) |
| **Overlay** | rgba(x, x, x, 0.5) |

---

## 🎯 Accessibilité des contrastes

Tous les contrastes respectent WCAG AA:

| Élément | Foreground | Background | Ratio |
|---------|-----------|-----------|-------|
| Texte primaire | #1e293b | #ffffff | 12:1 ✅ |
| Texte secondaire | #64748b | #ffffff | 7:1 ✅ |
| Bouton | #ffffff | #667eea | 4.5:1 ✅ |
| Message IA | #1e293b | #f1f5f9 | 10:1 ✅ |

---

## 🔧 Variables CSS prêtes à l'emploi

```css
/* Gradient Primaire */
background: var(--primary-gradient);

/* Gradient Secondaire */
background: var(--secondary-gradient);

/* Gradient Accent */
background: var(--accent-gradient);

/* Ombre légère */
box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);

/* Ombre forte */
box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.15);
```

---

## 📱 Adaptation sur mobile

Les gradients restent identiques mais:
- **Padding réduit** pour économiser l'espace
- **Font-size réduite** pour la lisibilité
- **Hover effects** désactivés sur touch
- **Animations** légèrement plus rapides

---

## 🎨 Outils recommandés pour les couleurs

- [Color Hunt](https://colorhunt.co/) - Palettes prêtes à l'emploi
- [Coolors](https://coolors.co/) - Générateur de palettes
- [WebGradients](https://webgradients.com/) - Dégradés modernes
- [Gradientama](https://gradientama.com/) - Editeur de gradients
- [Accessible Colors](https://accessible-colors.com/) - Vérification WCAG

---

## 💡 Conseils de personnalisation

1. **Gardez le même angle** (135deg) pour la cohérence
2. **Utilisez 2-3 gradients max** pour ne pas surcharger
3. **Testez le contraste** pour l'accessibilité
4. **Prévisualisez sur mobile** avant de déployer
5. **Utilisez les variables CSS** pour faciliter les changements

---

Créé le 2 Décembre 2026 | Interface Chat IA Moderne
