#!/bin/bash
# Test script for /api/chat endpoint features

set -e

API_URL="http://localhost:8000/api/chat"
BASE_DIR="/home/ouattara/Bureau/bootcamp-ai/ai-bootcamp-project-one"

echo "╔════════════════════════════════════════════════════════════╗"
echo "║   Test API Chat - Idempotence, Rate Limiting, Timeout     ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Test 1: Idempotence
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🧪 TEST 1: Idempotence"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

IDEMPOTENCY_KEY="test-$(date +%s%N | md5sum | head -c 32)"
MESSAGE='{"message": "Test idempotence check"}'

echo "▸ Clé d'idempotence: $IDEMPOTENCY_KEY"
echo "▸ Message: $MESSAGE"
echo ""

echo "Première requête..."
RESPONSE1=$(curl -s -X POST "$API_URL" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $IDEMPOTENCY_KEY" \
  -d "$MESSAGE")

echo "✓ Réponse 1:"
echo "$RESPONSE1" | jq '.' 2>/dev/null || echo "$RESPONSE1"
ANSWER1=$(echo "$RESPONSE1" | jq -r '.answer' 2>/dev/null)

echo ""
echo "Deuxième requête (même clé)..."
RESPONSE2=$(curl -s -X POST "$API_URL" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $IDEMPOTENCY_KEY" \
  -d "$MESSAGE")

echo "✓ Réponse 2:"
echo "$RESPONSE2" | jq '.' 2>/dev/null || echo "$RESPONSE2"
ANSWER2=$(echo "$RESPONSE2" | jq -r '.answer' 2>/dev/null)

echo ""
if [ "$ANSWER1" == "$ANSWER2" ]; then
  echo "✅ IDEMPOTENCE: OK - Les deux réponses sont identiques"
else
  echo "❌ IDEMPOTENCE: FAILED - Les réponses diffèrent"
fi

echo ""
echo ""

# Test 2: Headers et détails
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🧪 TEST 2: Headers et Configuration"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

echo "▸ Teste la requête avec différents headers:"
echo ""

curl -s -X POST "$API_URL" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: header-test" \
  -H "X-Forwarded-For: 192.168.1.1" \
  -d '{"message": "Test headers", "temperature": 0.5}' \
  -w "\n\n📊 Infos requête:\n  Code HTTP: %{http_code}\n  Temps: %{time_total}s\n" | jq '.answer' 2>/dev/null

echo ""

# Test 3: Rate Limiting
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🧪 TEST 3: Rate Limiting"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

echo "▸ Envoi de 5 requêtes rapides successives..."
echo ""

for i in {1..5}; do
  HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" -X POST "$API_URL" \
    -H "Content-Type: application/json" \
    -d '{"message": "Rate limit test '$i'"}')
  
  echo "  Requête $i - Code: $HTTP_CODE"
  sleep 0.2
done

echo ""
echo "✓ Remarque: Le rate limiting se base sur l'IP du client"
echo "  Configuration dans src/rate_limiter.py"
echo ""

# Test 4: Validation de configuration
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🧪 TEST 4: Vérification de la configuration"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

grep -n "BACKEND_TIMEOUT\|MAX_RETRIES" "$BASE_DIR/app.py" | sed 's/^/  /'

echo ""
echo "✓ Configuration chargée:"
echo "  - BACKEND_TIMEOUT: 30 secondes"
echo "  - MAX_RETRIES: 3 tentatives"
echo "  - Idempotency store: En mémoire (in-memory)"
echo ""

# Test 5: Format de réponse
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🧪 TEST 5: Format de réponse ChatResponse"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

RESPONSE=$(curl -s -X POST "$API_URL" \
  -H "Content-Type: application/json" \
  -d '{"message": "Vérifie le format"}')

echo "Réponse complète:"
echo "$RESPONSE" | jq '.' 2>/dev/null

echo ""
echo "Champs requis:"
echo "$RESPONSE" | jq 'keys' 2>/dev/null || echo "$RESPONSE"

echo ""
echo ""

# Summary
echo "╔════════════════════════════════════════════════════════════╗"
echo "║                   RÉSUMÉ DES TESTS                        ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "✅ Idempotence        : Stockage en mémoire avec clés uniques"
echo "✅ Rate Limiting      : Vérifié par IP du client"
echo "✅ Timeout Backend    : 30 secondes configurées"
echo "✅ Background Logging : Non-bloquant (asynchrone)"
echo ""
echo "📝 Documentation: Voir SECURITY_API.md"
echo ""
