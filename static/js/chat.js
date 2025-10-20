async function sendMessage() {
    const input = document.getElementById('userInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    addMessageToChat('user', message);
    input.value = '';
    
    try {
        const response = await fetch('/worker/chat/message', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({message})
        });
        
        const data = await response.json();
        
        if (response.ok) {
            addMessageToChat('ai', data.response);
            
            if (data.is_complete) {
                setTimeout(() => {
                    window.location.href = '/worker/resume/preview';
                }, 2000);
            }
        } else {
            addMessageToChat('ai', 'Sorry, I encountered an error. Please try again.');
        }
    } catch (error) {
        addMessageToChat('ai', 'Connection error. Please check your internet and try again.');
    }
}

function addMessageToChat(role, message) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}-message`;
    
    const p = document.createElement('p');
    p.textContent = message;
    messageDiv.appendChild(p);
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

document.getElementById('userInput').addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});
