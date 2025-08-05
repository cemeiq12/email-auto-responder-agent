# 📧 Gmail Email Agent Setup Guide

This guide will help you connect your email auto-responder agent to your Gmail account (`iqra1804@gmail.com`).

## 🚀 **Step-by-Step Setup**

### **Step 1: Install Dependencies**
```bash
pip install -r requirements_gmail.txt
```

### **Step 2: Set Up Google Cloud Project**

1. **Go to Google Cloud Console**
   - Visit: https://console.developers.google.com/
   - Sign in with your Google account (`iqra1804@gmail.com`)

2. **Create a New Project**
   - Click "Select a project" → "New Project"
   - Name it: "Email Auto-Responder Agent"
   - Click "Create"

3. **Enable Gmail API**
   - In your project, go to "APIs & Services" → "Library"
   - Search for "Gmail API"
   - Click on "Gmail API" → "Enable"

### **Step 3: Create OAuth 2.0 Credentials**

1. **Go to Credentials**
   - Navigate to "APIs & Services" → "Credentials"
   - Click "Create Credentials" → "OAuth client ID"

2. **Configure OAuth Consent Screen**
   - Choose "External" user type
   - Fill in required fields:
     - App name: "Email Auto-Responder"
     - User support email: `iqra1804@gmail.com`
     - Developer contact email: `iqra1804@gmail.com`
   - Add scopes:
     - `https://www.googleapis.com/auth/gmail.readonly`
     - `https://www.googleapis.com/auth/gmail.send`
     - `https://www.googleapis.com/auth/gmail.modify`

3. **Create OAuth Client ID**
   - Application type: "Desktop application"
   - Name: "Email Auto-Responder Desktop"
   - Click "Create"

4. **Download Credentials**
   - Click "Download JSON"
   - Save the file as `credentials.json` in the `starter_template` directory

### **Step 4: Run the Gmail Agent**

```bash
python gmail_email_agent.py
```

## 🔐 **First-Time Authentication**

When you run the agent for the first time:

1. **Browser will open** - Google OAuth consent screen
2. **Sign in** with `iqra1804@gmail.com`
3. **Grant permissions** - Allow the app to access your Gmail
4. **Authentication complete** - Browser will close automatically

## 📧 **What the Agent Does**

### **Automatic Email Processing:**
- ✅ **Scans unread emails** every 30 seconds
- ✅ **Categorizes emails** using AI (urgent, work, personal, spam, etc.)
- ✅ **Detects spam** with confidence scores
- ✅ **Sends auto-replies** for appropriate emails
- ✅ **Marks emails as read** after processing
- ✅ **Moves spam to spam folder**
- ✅ **Notifies about high-priority emails**

### **Email Categories:**
- **Urgent**: High priority, immediate attention needed
- **Work**: Work-related emails
- **Personal**: Personal emails
- **Spam**: Suspicious or unwanted emails
- **Newsletter**: Newsletters and subscriptions
- **Support**: Customer support requests
- **Meeting**: Meeting invitations
- **General**: General emails

## ⚙️ **Configuration Options**

### **Modify Processing Settings:**
```python
# In gmail_email_agent.py, line 450:
agent.run_email_processor(
    max_emails=5,        # Process up to 5 emails per cycle
    interval_seconds=30   # Check every 30 seconds
)
```

### **Customize Email Categories:**
```python
# In the GmailEmailAgent class:
self.email_categories = {
    "urgent": "High priority, requires immediate attention",
    "work": "Work-related emails",
    # Add your custom categories...
}
```

### **Adjust Spam Detection:**
```python
# Customize spam keywords:
self.spam_keywords = [
    "urgent action required", "claim your prize",
    # Add your custom spam keywords...
]
```

## 🔒 **Security & Privacy**

### **What the Agent Can Access:**
- ✅ **Read emails** - To analyze and categorize
- ✅ **Send emails** - To send auto-replies
- ✅ **Modify emails** - To mark as read/move to spam
- ❌ **Cannot access** - Your password or other Google services

### **Data Protection:**
- ✅ **Local processing** - All AI analysis happens locally
- ✅ **No data storage** - Emails are processed in memory only
- ✅ **Secure tokens** - OAuth tokens stored locally and encrypted

## 🚨 **Important Notes**

### **Before Running:**
1. **Ensure `credentials.json`** is in the same directory as `gmail_email_agent.py`
2. **Check your Gmail settings** - Make sure IMAP is enabled
3. **Test with a few emails first** - Start with a small batch

### **Safety Features:**
- **No auto-reply to spam** - Spam emails are never auto-replied to
- **High priority notifications** - You'll be notified of urgent emails
- **Manual review option** - You can review before any action is taken

## 🛠️ **Troubleshooting**

### **Common Issues:**

1. **"credentials.json not found"**
   - Download the credentials file from Google Cloud Console
   - Save as `credentials.json` in the project directory

2. **"Authentication failed"**
   - Check your internet connection
   - Ensure you're signed in with the correct Google account
   - Try deleting `token.pickle` and re-authenticating

3. **"Permission denied"**
   - Make sure you granted all required permissions during OAuth
   - Check that Gmail API is enabled in your Google Cloud project

4. **"No emails found"**
   - Check that you have unread emails in your Gmail
   - Verify the agent is connected to the correct account

## 📊 **Monitoring & Logs**

### **Real-time Monitoring:**
The agent provides real-time logs showing:
- 📧 **Email processing status**
- 📊 **Categorization results**
- 🛡️ **Spam detection scores**
- 📝 **Auto-reply status**
- 🔔 **High priority notifications**

### **Example Output:**
```
🔄 Checking for new emails... (14:30:25)
📧 Found 3 new emails

📧 Processing email 1/3
📧 Processing email: URGENT: Project deadline tomorrow
From: john.doe@company.com
📊 Category: urgent (confidence: 0.90)
🛡️ Spam detection: Clean (score: 0.10)
📝 Auto-reply generated: Thank you for your urgent email...
🔔 HIGH PRIORITY NOTIFICATION: URGENT: Project deadline tomorrow
Actions taken:
  • Marked as read
  • Auto-reply sent
  • High priority notification sent
```

## 🎯 **Next Steps**

1. **Run the setup** - Follow the steps above
2. **Test with a few emails** - Send yourself some test emails
3. **Monitor the logs** - Watch how the agent processes emails
4. **Customize settings** - Adjust categories and keywords as needed
5. **Scale up** - Increase processing frequency for more emails

## 📞 **Support**

If you encounter issues:
1. Check the troubleshooting section above
2. Verify your Google Cloud project setup
3. Ensure all dependencies are installed
4. Check your Gmail account permissions

---

**Your Gmail email auto-responder agent is ready to process real emails! 🚀** 