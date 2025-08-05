# AI Agents Collection

A comprehensive collection of AI agents built with modern frameworks including CrewAI, LangChain, and OpenAI. This repository contains multiple specialized agents for different use cases.

## 🤖 Available Agents

### 1. Email Auto-Responder Agent
- **File**: `gmail_email_agent.py`
- **Purpose**: Automatically categorize, respond to, and manage emails through Gmail API
- **Features**: AI-powered categorization, spam detection, auto-replies, notifications
- **Documentation**: `README_EMAIL_AGENT.md`

### 2. Instagram Management Agent
- **File**: `instagram_management_agent.py`
- **Purpose**: Create engaging Instagram content, optimize hashtags, analyze engagement
- **Features**: Content creation, hashtag optimization, engagement analysis, content calendars
- **Documentation**: `README_INSTAGRAM_AGENT.md`

### 3. RAG Assignment Solutions
- **File**: `RAG_Assignment_2_Solutions.ipynb`
- **Purpose**: Complete solutions for RAG (Retrieval-Augmented Generation) exercises
- **Features**: BM25 retrieval, semantic search, reciprocal rank fusion, RAG system implementation

## 🚀 Quick Start

### Email Auto-Responder
```bash
# Install dependencies
pip install -r requirements_gmail.txt

# Set up environment variables
export OPENAI_API_KEY='your-openai-api-key'

# Run the agent
python gmail_email_agent.py
```

### Instagram Management
```bash
# Install dependencies
pip install -r requirements_instagram.txt

# Set up environment variables
export OPENAI_API_KEY='your-openai-api-key'

# Run the agent
python instagram_management_agent.py
```

## 📋 Requirements

- Python 3.8+
- OpenAI API key
- Gmail API credentials (for email agent)
- Internet connection (for Instagram hashtag research)

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/ai-agents-collection.git
   cd ai-agents-collection
   ```

2. **Install dependencies**:
   ```bash
   # For email agent
   pip install -r requirements_gmail.txt
   
   # For Instagram agent
   pip install -r requirements_instagram.txt
   ```

3. **Set up environment variables**:
   ```bash
   export OPENAI_API_KEY='your-openai-api-key'
   ```

## 🔧 Configuration

### Email Agent Setup
1. Follow the instructions in `GMAIL_SETUP_GUIDE.md`
2. Place your `credentials.json` file in the project directory
3. Configure your Gmail account settings

### Instagram Agent Setup
1. Set your OpenAI API key
2. Customize brand name and niche in the agent initialization
3. Configure posting preferences and content themes

## 📁 Project Structure

```
ai-agents-collection/
├── gmail_email_agent.py              # Email auto-responder agent
├── instagram_management_agent.py      # Instagram management agent
├── requirements_gmail.txt             # Email agent dependencies
├── requirements_instagram.txt         # Instagram agent dependencies
├── README.md                         # This file
├── README_EMAIL_AGENT.md             # Email agent documentation
├── README_INSTAGRAM_AGENT.md         # Instagram agent documentation
├── GMAIL_SETUP_GUIDE.md             # Gmail API setup guide
├── RAG_Assignment_2_Solutions.ipynb  # RAG assignment solutions
└── credentials.json                  # Gmail API credentials (not in repo)
```

## 🎯 Use Cases

### Email Management
- **Automated Email Processing**: Categorize and respond to emails automatically
- **Spam Detection**: AI-powered spam filtering and handling
- **Priority Notifications**: Alert users about high-priority emails
- **Auto-Reply System**: Generate contextually appropriate responses

### Instagram Management
- **Content Creation**: Generate engaging Instagram posts and captions
- **Hashtag Optimization**: Research and recommend optimal hashtags
- **Engagement Analysis**: Analyze post performance and provide insights
- **Content Planning**: Create content calendars and posting schedules

### RAG System
- **Information Retrieval**: Implement BM25 and semantic search
- **Document Processing**: Process and analyze large document collections
- **Question Answering**: Build intelligent Q&A systems
- **Content Generation**: Generate responses based on retrieved information

## 🔒 Security

- API keys are stored in environment variables
- Gmail credentials are stored locally
- No sensitive data is logged
- Secure API communication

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
1. Check that all dependencies are installed
2. Verify your API keys are correct
3. Ensure you have the required credentials
4. Check the individual agent documentation

## 🔄 Updates

The agents continuously improve by:
- Staying updated with API changes
- Adapting to new algorithms and features
- Optimizing for better performance
- Adding new capabilities and use cases

---

**Note**: Each agent requires specific API keys and credentials. Please refer to individual documentation for setup instructions. 