# 🛡️ Sécurité et Résilience - Endpoint /api/chat

## 📌 Vue d'ensemble

L'endpoint `/api/chat` implémente trois mécanismes clés pour la robustesse et la sécurité:

1. **Idempotence** - Prévient les requêtes dupliquées
2. **Rate Limiting** - Prévient les abus et le spam
3. **Timeout** - Prévient les requêtes qui traînent

---

## 🔄 Idempotence

### Qu'est-ce que c'est?
L'idempotence garantit que l'envoi deux fois de la même requête retourne la même réponse sans double traitement.

### Implémentation
```python
# Client envoie la même requête avec le même idempotency_key
idempotency_store: dict[str, ChatResponse] = {}

if idempotency_key and idempotency_key in idempotency_store:
    return idempotency_store[idempotency_key]  # Retourne le cache
```

### Utilisation

#### Exemple 1: Avec curl
```bash
# Première requête
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: request-123" \
  -d '{"message": "Bonjour!"}'

# Réponse 1:
# {"answer": "Generated response...", "model": "gpt-3.5-turbo", "cached": false}

# Deuxième requête avec le même Idempotency-Key
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: request-123" \
  -d '{"message": "Bonjour!"}'

# Réponse 2 (identique, pas de retraitement):
# {"answer": "Generated response...", "model": "gpt-3.5-turbo", "cached": false}
```

#### Exemple 2: Avec JavaScript
```javascript
const idempotencyKey = generateUUID();

fetch('/api/chat', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Idempotency-Key': idempotencyKey  // Header important
  },
  body: JSON.stringify({
    message: "Bonjour!"
  })
});
```

#### Exemple 3: Avec Python
```python
import requests
import uuid

idempotency_key = str(uuid.uuid4())

response = requests.post(
    'http://localhost:8000/api/chat',
    headers={'Idempotency-Key': idempotency_key},
    json={'message': 'Bonjour!'}
)
```

### Configuration

Modifiez dans `app.py`:
```python
# Backend configuration
BACKEND_TIMEOUT = 30  # seconds
MAX_RETRIES = 3
```

### Limitations actuelles

⚠️ **In-memory storage**: Les données se perdent au redémarrage du serveur.

**Pour la production, utilisez:**
- Redis pour le cache distribué
- PostgreSQL pour la persistance
- Memcached pour les hautes performances

---

## 🚦 Rate Limiting

### Qu'est-ce que c'est?
Le rate limiting limite le nombre de requêtes par client pour prévenir les abus.

### Implémentation
```python
# Check rate limit par IP
client_ip = x_forwarded_for.split(",")[0].strip() if x_forwarded_for else "unknown"
try:
    check_rate_limit(client_ip)
except Exception as e:
    raise HTTPException(status_code=429, detail="Rate limit exceeded")
```

### Comportement

**Réponse en cas de dépassement:**
```http
HTTP/1.1 429 Too Many Requests
{"detail": "Rate limit exceeded"}
```

### Utilisation

#### Exemple: Tester le rate limiting
```bash
# Dépassez la limite configurée
for i in {1..20}; do
  curl -X POST http://localhost:8000/api/chat \
    -H "Content-Type: application/json" \
    -d '{"message": "Test"}'
done

# Après N requêtes (dépend de la config), vous recevrez:
# {"detail": "Rate limit exceeded"}
```

### Configuration

Modifiez `src/rate_limiter.py` pour ajuster les limites.

Exemple de configuration personnalisée:
```python
# 100 requêtes par minute par IP
RATE_LIMIT = 100
TIME_WINDOW = 60  # secondes
```

### IP Detection

Le endpoint détecte l'IP du client via:
1. Header `X-Forwarded-For` (proxies, load balancers)
2. IP directe de la requête (sinon)

```python
# Pour les proxies inverses
client_ip = x_forwarded_for.split(",")[0].strip()

# Format: "192.168.1.1, 10.0.0.1" → "192.168.1.1"
```

---

## ⏱️ Timeout

### Qu'est-ce que c'est?
Le timeout prévient les requêtes qui traînent indéfiniment.

### Implémentation
```python
BACKEND_TIMEOUT = 30  # secondes

try:
    response_text = await asyncio.wait_for(
        call_llm_with_retry(request.message),
        timeout=BACKEND_TIMEOUT
    )
except asyncio.TimeoutError:
    return ChatResponse(
        answer="Request timeout: Backend took too long to respond. Please try again.",
        model="error",
        cached=False
    )
```

### Comportement

**Après 30 secondes (par défaut):**
```json
{
  "answer": "Request timeout: Backend took too long to respond. Please try again.",
  "model": "error",
  "cached": false
}
```

### Configuration

Changez le timeout dans `app.py`:
```python
BACKEND_TIMEOUT = 30  # Augmentez si nécessaire
```

### Exemples de timeouts

| Timeout | Utilisation |
|---------|------------|
| 5s | Requêtes rapides, peu de données |
| 10s | Requêtes normales |
| 30s | Requêtes plus lourdes |
| 60s | Traitement long acceptable |
| 120s | Très long (attention au client!) |

---

## 🔄 Background Tasks

### Qu'est-ce que c'est?
Les background tasks permettent de sauvegarder les logs sans bloquer la réponse.

### Implémentation
```python
# Non-blocking: le client reçoit la réponse immédiatement
background_tasks.add_task(save_chat_log, request.message, response_text)

return chat_response  # Retourné avant la sauvegarde du log
```

### Avantages

✅ **Performance**: Réponse instantanée au client
✅ **Concurrence**: Logging asynchrone
✅ **Fiabilité**: Logging même en cas de lenteur

---

## 📊 Flux de la requête

```
Client envoie POST /api/chat
│
├─ Header: Idempotency-Key
├─ Header: X-Forwarded-For
└─ Body: {"message": "..."}
│
↓
1️⃣  RATE LIMITING CHECK
   └─ Vérifie l'IP du client
   └─ Si dépassé → 429 Too Many Requests
│
↓
2️⃣  IDEMPOTENCE CHECK
   └─ Vérifie si Idempotency-Key existe
   └─ Si oui → Retourne la réponse cachée
│
↓
3️⃣  TIMEOUT PROTECTION
   └─ Execute LLM avec timeout de 30s
   └─ Si timeout → Erreur appropriée
│
↓
4️⃣  BACKGROUND LOGGING
   └─ Sauvegarde le log de manière asynchrone
   └─ Client reçoit la réponse immédiatement
│
↓
Client reçoit ChatResponse
```

---

## 🧪 Tests

### Test 1: Idempotence
```bash
#!/bin/bash
KEY="test-$(date +%s)"

echo "Première requête..."
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $KEY" \
  -d '{"message": "Test idempotence"}' | jq

echo "Deuxième requête (même key)..."
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $KEY" \
  -d '{"message": "Test idempotence"}' | jq

# Les deux réponses doivent être identiques
```

### Test 2: Rate Limiting
```bash
#!/bin/bash

echo "Envoi de 10 requêtes rapides..."
for i in {1..10}; do
  curl -X POST http://localhost:8000/api/chat \
    -H "Content-Type: application/json" \
    -d '{"message": "Test"}' \
    -w "Status: %{http_code}\n" \
    -s -o /dev/null
  
  if [ $i -lt 10 ]; then
    sleep 0.1
  fi
done
```

### Test 3: Timeout
```bash
#!/bin/bash

# Augmentez BACKEND_TIMEOUT à 1s temporairement pour tester
echo "Test avec backend lent..."
time curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Test timeout"}' | jq
```

---

## 🔐 Sécurité en production

### Recommandations

✅ **Utilisez HTTPS** pour le transport chiffré
✅ **Redis** pour l'idempotence distribuée
✅ **Nginx/HAProxy** pour le rate limiting avancé
✅ **Reverse proxy** pour l'authentification
✅ **Logging centralisé** (ELK, Splunk)
✅ **Monitoring** du timeout et erreurs
✅ **API keys** pour l'authentification

### Configuration Nginx

```nginx
# Rate limiting
limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;
limit_req_status 429;

location /api/chat {
    limit_req zone=api burst=20 nodelay;
    proxy_pass http://backend;
    proxy_read_timeout 35s;  # Légèrement plus que le backend
}
```

### Configuration Redis (pour production)

```python
import redis
from typing import Optional

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def get_cached_response(key: str) -> Optional[ChatResponse]:
    cached = redis_client.get(key)
    if cached:
        return ChatResponse(**json.loads(cached))
    return None

def set_cached_response(key: str, response: ChatResponse) -> None:
    redis_client.setex(key, 3600, json.dumps(response.dict()))
```

---

## 📈 Monitoring

### Métriques à tracker

1. **Latence**: Temps moyen de réponse
2. **Erreurs timeout**: % de requêtes expirées
3. **Rate limiting**: Nb de 429 reçues
4. **Idempotence**: Hits vs misses du cache
5. **Logs**: Couverture et anomalies

### Exemple avec Prometheus

```python
from prometheus_client import Counter, Histogram

request_count = Counter('chat_requests_total', 'Total requests', ['status'])
request_duration = Histogram('chat_request_duration_seconds', 'Request duration')
timeout_count = Counter('chat_timeouts_total', 'Total timeouts')
```

---

## 🎯 Checklist

- [x] Idempotence: Même requête = même réponse
- [x] Rate limiting: Anti-spam
- [x] Timeout: Anti-hanging requests
- [x] Background logging: Non-blocking
- [x] Error handling: Messages clairs
- [ ] Production ready: Redis + Monitoring
- [ ] Documentation: Pour l'équipe

---

**Créé le 2 Décembre 2026 | Sécurité API Chat**
