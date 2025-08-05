# Email Auto-Responder AI Agent

An intelligent email management system that uses OpenAI's GPT-3.5 Turbo to automatically categorize, respond to, and manage emails through Gmail API integration.

## 🚀 Features

- **AI-Powered Email Categorization**: Automatically categorizes emails into different types (urgent, work, personal, spam, etc.)
- **Smart Spam Detection**: Uses AI to identify and handle spam emails
- **Auto-Reply System**: Generates contextually appropriate auto-replies for different email types
- **High-Priority Notifications**: Alerts users about important emails that require attention
- **Gmail Integration**: Seamless integration with Gmail API for real-time email processing
- **Rate Limit Handling**: Built-in mechanisms to handle API rate limits gracefully

## 📋 Requirements

- Python 3.8+
- OpenAI API key
- Gmail API credentials
- Google Cloud Project with Gmail API enabled

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/email-auto-responder-agent.git
   cd email-auto-responder-agent
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements_gmail.txt
   ```

3. **Set up environment variables**:
   - Create a `.env` file with your OpenAI API key:
     ```
     OPENAI_API_KEY=your-openai-api-key-here
     ```

4. **Set up Gmail API credentials**:
   - Follow the instructions in `GMAIL_SETUP_GUIDE.md`
   - Place your `credentials.json` file in the project directory

## 🔧 Configuration

### OpenAI API Setup
1. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. Add it to your `.env` file

### Gmail API Setup
1. Go to [Google Cloud Console](https://console.developers.google.com/)
2. Create a new project or select existing
3. Enable Gmail API
4. Create OAuth 2.0 credentials
5. Download credentials as `credentials.json`
6. Place `credentials.json` in the project directory

## 🚀 Usage

Run the email agent:

```bash
python gmail_email_agent.py
```

The agent will:
- Authenticate with Gmail
- Process unread emails automatically
- Categorize emails using AI
- Detect and handle spam
- Send auto-replies when appropriate
- Notify about high-priority emails

## 📁 Project Structure

```
email-auto-responder-agent/
├── gmail_email_agent.py          # Main email processing agent
├── requirements_gmail.txt         # Python dependencies
├── README.md                     # This file
├── GMAIL_SETUP_GUIDE.md         # Detailed Gmail API setup guide
├── README_EMAIL_AGENT.md         # Technical documentation
└── credentials.json              # Gmail API credentials (not in repo)
```

## 🔍 Email Categories

The agent categorizes emails into:
- **Urgent**: High priority, requires immediate attention
- **Work**: Work-related emails
- **Personal**: Personal emails
- **Spam**: Suspicious or unwanted emails
- **Newsletter**: Newsletters and subscriptions
- **Support**: Customer support or help requests
- **Meeting**: Meeting invitations and scheduling
- **General**: General emails

## 🛡️ Spam Detection

The agent uses AI to detect spam based on:
- Suspicious sender patterns
- Urgency tactics
- Unrealistic offers
- Poor grammar/spelling
- Suspicious links
- Unusual formatting

## 📧 Auto-Reply Types

- **Urgent acknowledgment**: For high-priority emails
- **Meeting confirmation**: For meeting invitations
- **General acknowledgment**: For standard emails

## ⚙️ Configuration Options

You can modify the agent behavior by editing `gmail_email_agent.py`:

- `max_emails`: Number of emails to process per cycle (default: 5)
- `interval_seconds`: Time between email checks (default: 30)
- Email categories and keywords
- Spam detection rules
- Auto-reply templates

## 🔒 Security

- API keys are stored in environment variables
- Gmail credentials are stored locally
- No sensitive data is logged
- OAuth 2.0 authentication for Gmail access

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

If you encounter any issues:
1. Check the `GMAIL_SETUP_GUIDE.md` for setup instructions
2. Ensure all dependencies are installed
3. Verify your API keys are correct
4. Check that Gmail API is enabled in your Google Cloud project

## 🔄 Updates

The agent runs continuously and will:
- Check for new emails every 30 seconds (configurable)
- Process up to 5 emails per cycle (configurable)
- Handle rate limits automatically
- Provide real-time status updates

---

**Note**: This agent requires active internet connection and valid API credentials to function properly. 