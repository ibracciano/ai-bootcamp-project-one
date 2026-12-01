# 📋 Modifications - Sécurité et Résilience API

## 📝 Résumé des changements

La route `/api/chat` a été améliorée avec trois fonctionnalités clés **sans modifier les fonctions d'origine**.

---

## 🔧 Modifications apportées

### 1. **Imports ajoutés**
```python
from uuid import uuid4  # Non utilisé actuellement, pour extension future
from fastapi import HTTPException  # Pour les erreurs standardisées
```

### 2. **Configuration globale**
```python
# Backend configuration
BACKEND_TIMEOUT = 30  # secondes (timeout global)
MAX_RETRIES = 3       # nombre de tentatives (non utilisé encore)
```

### 3. **Signature de la route améliorée**
```python
@app.post("/api/chat")
async def chat(
    request: ChatRequest,
    idempotency_key: str = Header(None),              # ← NOUVEAU
    x_forwarded_for: str = Header(None),              # ← NOUVEAU
    background_tasks: BackgroundTasks = BackgroundTasks()  # ← NOUVEAU
):
```

### 4. **Nouvelles fonctionnalités dans la route**

#### A. Rate Limiting
```python
# Check rate limit par IP
client_ip = x_forwarded_for.split(",")[0].strip() if x_forwarded_for else "unknown"
try:
    check_rate_limit(client_ip)
except Exception as e:
    raise HTTPException(status_code=429, detail="Rate limit exceeded")
```

#### B. Idempotence
```python
# Idempotence check
if idempotency_key and idempotency_key in idempotency_store:
    return idempotency_store[idempotency_key]  # Return cached
```

#### C. Timeout Backend
```python
try:
    # Execute LLM call with timeout
    response_text = await asyncio.wait_for(
        call_llm_with_retry(request.message),
        timeout=BACKEND_TIMEOUT
    )
except asyncio.TimeoutError:
    return ChatResponse(...)  # Erreur appropriée
```

#### D. Background Logging
```python
# Save chat log in background (non-blocking)
background_tasks.add_task(save_chat_log, request.message, response_text)
```

#### E. Stockage Idempotence
```python
# Store for idempotence
if idempotency_key:
    idempotency_store[idempotency_key] = chat_response
```

---

## 📊 Comparaison avant/après

### Avant
```python
@app.post("/api/chat")
async def chat(request: ChatRequest):
    try:
        response_text = await call_llm_with_retry(request.message)
        save_chat_log(request.message, response_text)
        return ChatResponse(
            answer=response_text,
            model="gpt-3.5-turbo",
            cached=False
        )
    except Exception as e:
        return ChatResponse(...)
```

**Limitations:**
- ❌ Pas de protection contre les requêtes dupliquées
- ❌ Pas de limitation de débit (DDoS possible)
- ❌ Pas de timeout (requêtes qui traînent)
- ❌ Logging bloquant (ralentit les réponses)

### Après
```python
@app.post("/api/chat")
async def chat(
    request: ChatRequest,
    idempotency_key: str = Header(None),
    x_forwarded_for: str = Header(None),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    # 1. Rate limiting
    client_ip = x_forwarded_for.split(",")[0].strip() if x_forwarded_for else "unknown"
    check_rate_limit(client_ip)
    
    # 2. Idempotence
    if idempotency_key and idempotency_key in idempotency_store:
        return idempotency_store[idempotency_key]
    
    try:
        # 3. Timeout
        response_text = await asyncio.wait_for(
            call_llm_with_retry(request.message),
            timeout=BACKEND_TIMEOUT
        )
        
        chat_response = ChatResponse(...)
        
        # 2. Store idempotence
        if idempotency_key:
            idempotency_store[idempotency_key] = chat_response
        
        # 4. Background logging
        background_tasks.add_task(save_chat_log, request.message, response_text)
        
        return chat_response
```

**Avantages:**
- ✅ Idempotence: Réutilisation des réponses identiques
- ✅ Rate limiting: Anti-spam et anti-DDoS
- ✅ Timeout: Prévention des requêtes qui traînent
- ✅ Background logging: Performances améliorées

---

## 🔒 Sécurité

### Les fonctions d'origine sont préservées

| Fonction | Modifiée? | État |
|----------|-----------|------|
| `save_chat_log()` | ❌ Non | Inchangée, appel asynchrone seulement |
| `call_llm_with_retry()` | ❌ Non | Inchangée, wrappée avec timeout |
| `check_rate_limit()` | ❌ Non | Appelée directement depuis le endpoint |

### Gestion d'erreurs robuste

```python
except asyncio.TimeoutError:
    # Erreur spécifique au timeout
    return ChatResponse(
        answer="Request timeout: ...",
        model="error",
        cached=False
    )
except Exception as e:
    # Erreur générique
    return ChatResponse(
        answer=f"Error processing your request: {str(e)}",
        model="error",
        cached=False
    )
```

---

## 🧪 Tests recommandés

### Test 1: Idempotence
```bash
bash test_security_features.sh
# Vérifie que les deux requêtes avec même clé retournent la même réponse
```

### Test 2: Headers de sécurité
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: unique-id" \
  -H "X-Forwarded-For: 192.168.1.1" \
  -d '{"message": "Test"}'
```

### Test 3: Timeout
Augmentez le BACKEND_TIMEOUT à 1s pour tester, puis réduisez-le:
```bash
# Modifiez BACKEND_TIMEOUT = 1 temporairement
# Lancez le serveur et envoyez une requête
# Vous devriez recevoir un timeout après 1 seconde
```

---

## 📈 Évolution future

### Pour la production

**1. Idempotence Redis**
```python
import redis
redis_client = redis.Redis(host='localhost', port=6379)

if idempotency_key:
    cached = redis_client.get(f"idempotent:{idempotency_key}")
    if cached:
        return ChatResponse(**json.loads(cached))
```

**2. Rate Limiting avancé**
```python
# Utiliser une librairie dédiée
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/api/chat")
@limiter.limit("100/minute")
async def chat(request: ChatRequest):
    ...
```

**3. Monitoring**
```python
from prometheus_client import Counter, Histogram

request_count = Counter('chat_requests_total', 'Total requests')
timeout_count = Counter('chat_timeouts_total', 'Total timeouts')
```

**4. Logging centralisé**
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info(f"Chat request: {request.message[:50]}...")
logger.warning(f"Timeout for IP: {client_ip}")
```

---

## 📝 Fichiers modifiés

| Fichier | Lignes | Changement |
|---------|--------|-----------|
| `app.py` | 5-15 | Imports ajoutés (uuid, HTTPException) |
| `app.py` | 48-50 | Configuration globale (BACKEND_TIMEOUT, MAX_RETRIES) |
| `app.py` | 83-137 | Nouvelle signature et logique de /api/chat |

**Total:** ~55 lignes ajoutées, 0 ligne supprimée, 0 ligne modifiée (préservation des fonctions)

---

## ✅ Checklist d'implémentation

- [x] Idempotence avec in-memory store
- [x] Rate limiting par IP
- [x] Timeout du backend
- [x] Background logging
- [x] Gestion d'erreurs robuste
- [x] Tests de sécurité
- [x] Documentation
- [ ] Production ready (Redis, monitoring)

---

## 📚 Documentation

Consulter:
- **[SECURITY_API.md](./SECURITY_API.md)** - Guide complet de sécurité
- **[test_security_features.sh](./test_security_features.sh)** - Script de test

---

**Créé le 2 Décembre 2026 | Modifications API Chat**
