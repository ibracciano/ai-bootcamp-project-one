// Chat application logic
const messagesContainer = document.getElementById('messagesContainer');
const messageInput = document.getElementById('messageInput');
const chatForm = document.getElementById('chatForm');
const sendBtn = document.getElementById('sendBtn');
const statusBar = document.getElementById('statusBar');

// Auto-scroll to bottom
function scrollToBottom() {
    setTimeout(() => {
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }, 100);
}

// Add message to chat
function addMessage(text, isUser) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user' : 'ai'}`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = text;
    
    messageDiv.appendChild(contentDiv);
    messagesContainer.appendChild(messageDiv);
    scrollToBottom();
}

// Add loading indicator
function addLoadingMessage() {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message ai';
    messageDiv.id = 'loading-message';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = '<div class="loading-dots"><span></span><span></span><span></span></div>';
    
    messageDiv.appendChild(contentDiv);
    messagesContainer.appendChild(messageDiv);
    scrollToBottom();
}

// Remove loading indicator
function removeLoadingMessage() {
    const loadingMsg = document.getElementById('loading-message');
    if (loadingMsg) {
        loadingMsg.remove();
    }
}

// Set status message
function setStatus(message, isLoading = false) {
    statusBar.textContent = message;
    statusBar.classList.toggle('loading', isLoading);
}

// Clear status message
function clearStatus() {
    statusBar.textContent = '';
    statusBar.classList.remove('loading');
}

// Send message to backend
async function sendMessage(event) {
    event.preventDefault();
    
    const message = messageInput.value.trim();
    if (!message) return;
    
    // Add user message to chat
    addMessage(message, true);
    messageInput.value = '';
    
    // Disable send button
    sendBtn.disabled = true;
    addLoadingMessage();
    setStatus('Réflexion en cours...', true);
    
    try {
        // Send to your backend chat endpoint
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ 
                message: message,
                temperature: 0.7
            })
        });
        
        if (!response.ok) {
            throw new Error(`Erreur serveur: ${response.status}`);
        }
        
        // Parse JSON response
        const data = await response.json();
        
        removeLoadingMessage();
        // The backend returns 'answer' field according to ChatResponse model
        addMessage(data.answer || data.response || 'Pas de réponse reçue', false);
        clearStatus();
        
    } catch (error) {
        console.error('Error:', error);
        removeLoadingMessage();
        addMessage('Désolé, une erreur s\'est produite. Veuillez vérifier votre connexion.', false);
        setStatus(`Erreur: ${error.message}`, false);
    } finally {
        sendBtn.disabled = false;
        messageInput.focus();
    }
}

// Handle quick action button clicks
function quickMessage(text) {
    messageInput.value = text;
    messageInput.focus();
    // Optional: auto-submit the form
    // chatForm.dispatchEvent(new Event('submit'));
}

// Set up event listeners
chatForm.addEventListener('submit', sendMessage);

// Focus input on load
messageInput.focus();

// Prevent default Enter key behavior if needed
messageInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        chatForm.dispatchEvent(new Event('submit'));
    }
});
