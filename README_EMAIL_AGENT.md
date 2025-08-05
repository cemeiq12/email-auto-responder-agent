# 📧 Email Auto-Responder AI Agent

A sophisticated AI agent using OpenAI's GPT API that automatically processes emails, categorizes them, generates auto-replies, detects spam, and notifies about high-priority emails.

## 🚀 Features

### 📊 **Email Categorization**
- **Urgent**: High priority emails requiring immediate attention
- **Work**: Work-related emails
- **Personal**: Personal emails
- **Spam**: Suspicious or unwanted emails
- **Newsletter**: Newsletters and subscriptions
- **Support**: Customer support or help requests
- **Meeting**: Meeting invitations and scheduling
- **General**: General emails

### 🛡️ **Spam Detection**
- Analyzes email content, sender patterns, and subject lines
- Detects urgency tactics and suspicious keywords
- Provides spam scores and recommended actions
- Supports quarantine, delete, or mark-as-read actions

### 📝 **Auto-Reply Generation**
- Generates contextually appropriate auto-replies
- Maintains professional tone and sets expectations
- Handles different email types (urgent, meeting, support, etc.)
- Keeps replies concise and informative

### 🔔 **Priority Notifications**
- Identifies high-priority emails automatically
- Creates notifications for urgent matters
- Tracks email processing history
- Provides summary statistics

## 🎯 **How It Works**

### 1. **Email Processing Pipeline**
```
Email Input → Categorization → Spam Detection → Auto-Reply → Notification
```

### 2. **AI-Powered Analysis**
- Uses GPT-3.5 Turbo for fast, accurate processing
- Analyzes email content, sender, and subject
- Provides confidence scores for decisions
- Falls back to rule-based processing if AI fails

### 3. **Smart Actions**
- **Spam emails**: Marked and quarantined
- **High priority**: Immediate notifications sent
- **Meeting requests**: Auto-acknowledgment generated
- **Support requests**: Professional acknowledgment sent

## 📋 **Usage**

### **Basic Usage**
```python
from gemini_email_agent import EmailAutoResponderAgent

# Initialize agent
agent = EmailAutoResponderAgent()

# Process an email
email_data = {
    "sender": "john@company.com",
    "subject": "URGENT: Project deadline",
    "content": "Need your input on the project due tomorrow...",
    "timestamp": "2024-01-15T10:30:00"
}

result = agent.process_email(email_data)
```

### **Run Demo**
```bash
python gemini_email_agent.py
```

## 📊 **Sample Output**

```
🚀 EMAIL AUTO-RESPONDER AI AGENT
==================================================
✅ Agent initialized successfully!

📧 Processing 5 sample emails...
--------------------------------------------------

📧 Email 1/5
📧 Processing email: URGENT: Project deadline tomorrow
From: john.doe@company.com
📊 Category: urgent (confidence: 0.85)
🛡️ Spam detection: Clean (score: 0.10)
📝 Auto-reply generated: Thank you for your urgent email. I've received your message and will respond as soon as possible...
🔔 HIGH PRIORITY NOTIFICATION: URGENT: Project deadline tomorrow
Actions taken:
  • Auto-reply sent
  • High priority notification sent
  • Flagged as urgent
```

## 🔧 **Configuration**

### **Email Categories**
You can customize email categories in the `email_categories` dictionary:

```python
self.email_categories = {
    "urgent": "High priority, requires immediate attention",
    "work": "Work-related emails",
    # Add your custom categories...
}
```

### **Spam Keywords**
Customize spam detection keywords:

```python
self.spam_keywords = [
    "urgent action required", "claim your prize",
    # Add your custom spam keywords...
]
```

### **Priority Keywords**
Define what constitutes high priority:

```python
self.priority_keywords = [
    "urgent", "asap", "emergency", "critical",
    # Add your custom priority keywords...
]
```

## 📈 **Analytics & Reporting**

### **Email Summary**
Get comprehensive statistics:

```python
summary = agent.get_email_summary()
print(f"Total emails: {summary['total_emails']}")
print(f"Spam detected: {summary['spam_count']}")
print(f"Auto-replies sent: {summary['auto_replies_sent']}")
print(f"High priority notifications: {summary['notifications_sent']}")
```

### **Notifications**
Access pending notifications:

```python
notifications = agent.get_notifications()
for notification in notifications:
    print(f"🔔 {notification['message']}")
```

## 🛠️ **Integration Examples**

### **With Email Service**
```python
# Example integration with email service
def process_inbox():
    emails = fetch_emails_from_inbox()
    agent = EmailAutoResponderAgent()
    
    for email in emails:
        result = agent.process_email(email)
        
        if result['spam_analysis']['is_spam']:
            move_to_spam_folder(email)
        elif result['categorization']['priority_level'] == 'high':
            send_notification(result['notification'])
```

### **With Webhook**
```python
# Webhook endpoint for email processing
@app.route('/process-email', methods=['POST'])
def process_email_webhook():
    email_data = request.json
    agent = EmailAutoResponderAgent()
    result = agent.process_email(email_data)
    return jsonify(result)
```

## 🔒 **Security Features**

- **API Key Management**: Secure API key handling
- **Error Handling**: Graceful fallbacks when AI fails
- **Input Validation**: Sanitizes email content
- **Rate Limiting**: Built-in rate limit awareness

## 📝 **Customization**

### **Custom Auto-Reply Templates**
```python
self.auto_reply_templates = {
    "custom_template": "Your custom auto-reply message here...",
    # Add your templates...
}
```

### **Custom Spam Detection Rules**
```python
def custom_spam_detection(self, content, sender, subject):
    # Your custom spam detection logic
    pass
```

## 🚀 **Performance**

- **Fast Processing**: Uses Gemini 1.5 Flash for speed
- **Efficient**: Processes emails in milliseconds
- **Scalable**: Handles large email volumes
- **Reliable**: Fallback mechanisms ensure uptime

## 📞 **Support**

For questions or issues:
1. Check the demo output for examples
2. Review the configuration options
3. Test with sample emails first
4. Monitor the agent's performance metrics

## 🎯 **Next Steps**

1. **Run the demo** to see it in action
2. **Customize categories** for your needs
3. **Integrate with your email service**
4. **Monitor performance** and adjust settings
5. **Scale up** for production use

---

**Built with ❤️ using OpenAI GPT API and LangChain** 