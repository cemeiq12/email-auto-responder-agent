# =============================================================================
# Gmail Email Auto-Responder AI Agent
# =============================================================================
# This agent connects to Gmail and processes real emails using OpenAI

from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.schema import HumanMessage, SystemMessage
import os
import json
from datetime import datetime
import time
from typing import Dict, List, Tuple
import base64
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import pickle
import os.path
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Load API key from environment variable
api_key = os.environ.get("OPENAI_API_KEY")
if not api_key:
    print("⚠️  Warning: OPENAI_API_KEY environment variable not set")
    print("💡 Please set your OpenAI API key as an environment variable")
    print("   Example: export OPENAI_API_KEY='your-api-key-here'")
    print("   Or create a .env file with: OPENAI_API_KEY=your-api-key-here")
    exit(1)

# Initialize OpenAI model
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.3,
    max_tokens=2048
)

class GmailEmailAgent:
    def __init__(self, gmail_address="iqra1804@gmail.com"):
        self.llm = llm
        self.gmail_address = gmail_address
        self.service = None
        self.email_categories = {
            "urgent": "High priority, requires immediate attention",
            "work": "Work-related emails",
            "personal": "Personal emails",
            "spam": "Suspicious or unwanted emails",
            "newsletter": "Newsletters and subscriptions",
            "support": "Customer support or help requests",
            "meeting": "Meeting invitations and scheduling",
            "general": "General emails"
        }
        
        self.spam_keywords = [
            "urgent action required", "claim your prize", "limited time offer",
            "make money fast", "free gift", "click here", "act now",
            "exclusive offer", "you've won", "claim now"
        ]
        
        self.priority_keywords = [
            "urgent", "asap", "emergency", "critical", "deadline",
            "important", "priority", "immediate", "time-sensitive"
        ]
        
        self.email_history = []
        self.notifications = []
        self.processed_emails = set()  # Track processed email IDs
        
        # Gmail API scopes
        self.SCOPES = [
            'https://www.googleapis.com/auth/gmail.readonly',
            'https://www.googleapis.com/auth/gmail.send',
            'https://www.googleapis.com/auth/gmail.modify'
        ]
        
    def authenticate_gmail(self):
        """Authenticate with Gmail API"""
        creds = None
        
        # Check if token file exists
        if os.path.exists('token.pickle'):
            with open('token.pickle', 'rb') as token:
                creds = pickle.load(token)
        
        # If no valid credentials, let user log in
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                print("🔐 Gmail Authentication Required")
                print("=" * 50)
                print("1. Go to: https://console.developers.google.com/")
                print("2. Create a new project or select existing")
                print("3. Enable Gmail API")
                print("4. Create OAuth 2.0 credentials")
                print("5. Download credentials as 'credentials.json'")
                print("6. Place 'credentials.json' in this directory")
                print("=" * 50)
                
                if not os.path.exists('credentials.json'):
                    print("❌ credentials.json not found!")
                    print("Please download your Gmail API credentials and save as 'credentials.json'")
                    return False
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    'credentials.json', self.SCOPES)
                creds = flow.run_local_server(port=0)
            
            # Save credentials for next run
            with open('token.pickle', 'wb') as token:
                pickle.dump(creds, token)
        
        try:
            self.service = build('gmail', 'v1', credentials=creds)
            print(f"✅ Successfully authenticated with Gmail: {self.gmail_address}")
            return True
        except Exception as e:
            print(f"❌ Gmail authentication failed: {e}")
            return False
    
    def get_unread_emails(self, max_results=10):
        """Get unread emails from Gmail"""
        try:
            # Get unread emails
            results = self.service.users().messages().list(
                userId='me', 
                labelIds=['UNREAD'],
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            emails = []
            
            for message in messages:
                msg_id = message['id']
                
                # Skip if already processed
                if msg_id in self.processed_emails:
                    continue
                
                # Get full message details
                msg = self.service.users().messages().get(
                    userId='me', 
                    id=msg_id,
                    format='full'
                ).execute()
                
                # Extract email data
                headers = msg['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
                sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')
                date = next((h['value'] for h in headers if h['name'] == 'Date'), '')
                
                # Extract body
                body = self._extract_email_body(msg['payload'])
                
                email_data = {
                    'id': msg_id,
                    'sender': sender,
                    'subject': subject,
                    'content': body,
                    'timestamp': date,
                    'snippet': msg.get('snippet', '')
                }
                
                emails.append(email_data)
            
            return emails
            
        except HttpError as error:
            print(f"❌ Error fetching emails: {error}")
            return []
    
    def _extract_email_body(self, payload):
        """Extract email body from Gmail API response"""
        body = ""
        
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    if 'data' in part['body']:
                        body += base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                elif part['mimeType'] == 'text/html':
                    if 'data' in part['body']:
                        # For HTML emails, we'll use the text version if available
                        if not body:
                            body += base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
        else:
            if 'data' in payload['body']:
                body = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')
        
        return body
    
    def categorize_email(self, email_content: str, sender: str, subject: str) -> Dict:
        """Categorize email using AI"""
        
        prompt = f"""
        Analyze this email and categorize it into one of these categories:
        {json.dumps(self.email_categories, indent=2)}
        
        Email Details:
        From: {sender}
        Subject: {subject}
        Content: {email_content[:500]}...
        
        Return a JSON response with:
        - category: the main category
        - confidence: confidence score (0-1)
        - reasoning: brief explanation
        - priority_level: "high", "medium", "low"
        - requires_auto_reply: true/false
        - auto_reply_type: type of auto-reply if needed
        """
        
        try:
            response = self.llm.invoke(prompt)
            result = json.loads(response.content)
            return result
        except Exception as e:
            return self._fallback_categorization(email_content, sender, subject)
    
    def _fallback_categorization(self, content: str, sender: str, subject: str) -> Dict:
        """Fallback categorization when AI fails"""
        content_lower = content.lower() + " " + subject.lower()
        
        if any(keyword in content_lower for keyword in self.spam_keywords):
            return {
                "category": "spam",
                "confidence": 0.8,
                "reasoning": "Contains spam keywords",
                "priority_level": "low",
                "requires_auto_reply": False,
                "auto_reply_type": None
            }
        
        if any(keyword in content_lower for keyword in self.priority_keywords):
            return {
                "category": "urgent",
                "confidence": 0.7,
                "reasoning": "Contains priority keywords",
                "priority_level": "high",
                "requires_auto_reply": True,
                "auto_reply_type": "urgent_acknowledgment"
            }
        
        return {
            "category": "general",
            "confidence": 0.5,
            "reasoning": "Default categorization",
            "priority_level": "medium",
            "requires_auto_reply": False,
            "auto_reply_type": None
        }
    
    def detect_spam(self, email_content: str, sender: str, subject: str) -> Dict:
        """Detect spam using AI"""
        
        prompt = f"""
        Analyze this email for spam indicators:
        
        From: {sender}
        Subject: {subject}
        Content: {email_content[:300]}...
        
        Check for:
        1. Suspicious sender patterns
        2. Urgency tactics
        3. Unrealistic offers
        4. Poor grammar/spelling
        5. Suspicious links
        6. Unusual formatting
        
        Return JSON with:
        - is_spam: true/false
        - spam_score: 0-1
        - spam_reasons: list of reasons
        - recommended_action: "delete", "quarantine", "mark_as_read"
        """
        
        try:
            response = self.llm.invoke(prompt)
            return json.loads(response.content)
        except Exception as e:
            return self._fallback_spam_detection(email_content, sender, subject)
    
    def _fallback_spam_detection(self, content: str, sender: str, subject: str) -> Dict:
        """Fallback spam detection"""
        content_lower = content.lower() + " " + subject.lower()
        spam_score = 0
        
        spam_keywords_found = [kw for kw in self.spam_keywords if kw in content_lower]
        if spam_keywords_found:
            spam_score += 0.4
        
        if any(pattern in sender.lower() for pattern in ['noreply', 'no-reply', 'donotreply']):
            spam_score += 0.2
        
        urgency_words = ['urgent', 'act now', 'limited time', 'expires']
        if any(word in content_lower for word in urgency_words):
            spam_score += 0.3
        
        is_spam = spam_score > 0.5
        
        return {
            "is_spam": is_spam,
            "spam_score": spam_score,
            "spam_reasons": spam_keywords_found,
            "recommended_action": "delete" if spam_score > 0.7 else "quarantine"
        }
    
    def generate_auto_reply(self, email_data: Dict, original_email: str) -> str:
        """Generate auto-reply using AI"""
        
        prompt = f"""
        Generate a professional auto-reply for this email:
        
        Original Email:
        {original_email}
        
        Email Analysis:
        Category: {email_data['category']}
        Priority: {email_data['priority_level']}
        Auto-reply type: {email_data['auto_reply_type']}
        
        Create a brief, professional auto-reply that:
        1. Acknowledges receipt of the email
        2. Sets appropriate expectations for response time
        3. Provides relevant information or next steps
        4. Maintains a professional tone
        
        Keep the reply under 100 words.
        """
        
        try:
            response = self.llm.invoke(prompt)
            return response.content.strip()
        except Exception as e:
            return self._fallback_auto_reply(email_data)
    
    def _fallback_auto_reply(self, email_data: Dict) -> str:
        """Fallback auto-reply"""
        if email_data['category'] == 'urgent':
            return "Thank you for your urgent email. I've received your message and will respond as soon as possible. For immediate assistance, please contact our support team."
        elif email_data['category'] == 'meeting':
            return "Thank you for the meeting invitation. I'll review the details and confirm my availability shortly."
        else:
            return "Thank you for your email. I've received your message and will get back to you within 24 hours."
    
    def send_auto_reply(self, original_email_id: str, reply_text: str, original_sender: str):
        """Send auto-reply email"""
        try:
            # Create reply message
            message = MIMEMultipart()
            message['to'] = original_sender
            message['subject'] = 'Re: ' + 'Auto-Reply'
            message['from'] = self.gmail_address
            
            # Add reply text
            text_part = MIMEText(reply_text, 'plain')
            message.attach(text_part)
            
            # Encode message
            raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
            
            # Send email
            sent_message = self.service.users().messages().send(
                userId='me', 
                body={'raw': raw_message}
            ).execute()
            
            print(f"📧 Auto-reply sent to {original_sender}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to send auto-reply: {e}")
            return False
    
    def mark_email_as_read(self, email_id: str):
        """Mark email as read"""
        try:
            self.service.users().messages().modify(
                userId='me',
                id=email_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
            return True
        except Exception as e:
            print(f"❌ Failed to mark email as read: {e}")
            return False
    
    def move_to_spam(self, email_id: str):
        """Move email to spam folder"""
        try:
            self.service.users().messages().modify(
                userId='me',
                id=email_id,
                body={'addLabelIds': ['SPAM']}
            ).execute()
            return True
        except Exception as e:
            print(f"❌ Failed to move email to spam: {e}")
            return False
    
    def process_email(self, email_data: Dict) -> Dict:
        """Process a single email through the complete pipeline"""
        
        email_id = email_data['id']
        sender = email_data['sender']
        subject = email_data['subject']
        content = email_data['content']
        
        print(f"\n📧 Processing email: {subject}")
        print(f"From: {sender}")
        
        # Step 1: Categorize email
        categorization = self.categorize_email(content, sender, subject)
        print(f"📊 Category: {categorization['category']} (confidence: {categorization['confidence']:.2f})")
        
        # Step 2: Detect spam
        spam_analysis = self.detect_spam(content, sender, subject)
        print(f"🛡️ Spam detection: {'SPAM' if spam_analysis['is_spam'] else 'Clean'} (score: {spam_analysis['spam_score']:.2f})")
        
        # Step 3: Take actions based on analysis
        actions_taken = []
        
        if spam_analysis['is_spam']:
            if spam_analysis['recommended_action'] == 'delete':
                print("🗑️ Moving email to spam folder")
                if self.move_to_spam(email_id):
                    actions_taken.append("Moved to spam")
            else:
                print("⚠️ Email flagged as spam but kept for review")
                actions_taken.append("Flagged as spam")
        else:
            # Mark as read
            self.mark_email_as_read(email_id)
            actions_taken.append("Marked as read")
            
            # Generate and send auto-reply if needed
            if categorization['requires_auto_reply']:
                auto_reply = self.generate_auto_reply(categorization, content)
                print(f"📝 Auto-reply generated: {auto_reply[:100]}...")
                
                if self.send_auto_reply(email_id, auto_reply, sender):
                    actions_taken.append("Auto-reply sent")
        
        # Step 4: Create notification for high priority
        if categorization['priority_level'] == 'high' and not spam_analysis['is_spam']:
            notification = {
                "type": "high_priority",
                "subject": subject,
                "sender": sender,
                "timestamp": email_data['timestamp'],
                "message": f"High priority email from {sender}: {subject}"
            }
            self.notifications.append(notification)
            print(f"🔔 HIGH PRIORITY NOTIFICATION: {subject}")
            actions_taken.append("High priority notification sent")
        
        # Store email in history
        email_record = {
            "id": email_id,
            "timestamp": email_data['timestamp'],
            "sender": sender,
            "subject": subject,
            "category": categorization['category'],
            "priority": categorization['priority_level'],
            "spam_score": spam_analysis['spam_score'],
            "auto_reply_sent": "Auto-reply sent" in actions_taken,
            "notification_sent": "High priority notification sent" in actions_taken
        }
        self.email_history.append(email_record)
        
        # Mark as processed
        self.processed_emails.add(email_id)
        
        return {
            "email_id": email_id,
            "categorization": categorization,
            "spam_analysis": spam_analysis,
            "actions_taken": actions_taken
        }
    
    def run_email_processor(self, max_emails=10, interval_seconds=60):
        """Run the email processor continuously"""
        print(f"🚀 Starting Gmail Email Processor for {self.gmail_address}")
        print("=" * 60)
        
        if not self.authenticate_gmail():
            print("❌ Failed to authenticate with Gmail")
            return
        
        print(f"✅ Connected to Gmail: {self.gmail_address}")
        print(f"⏰ Checking for new emails every {interval_seconds} seconds")
        print(f"📧 Processing up to {max_emails} emails per cycle")
        print("=" * 60)
        
        try:
            while True:
                print(f"\n🔄 Checking for new emails... ({datetime.now().strftime('%H:%M:%S')})")
                
                # Get unread emails
                emails = self.get_unread_emails(max_emails)
                
                if emails:
                    print(f"📧 Found {len(emails)} new emails")
                    
                    for i, email_data in enumerate(emails, 1):
                        print(f"\n📧 Processing email {i}/{len(emails)}")
                        result = self.process_email(email_data)
                        
                        if result['actions_taken']:
                            print("Actions taken:")
                            for action in result['actions_taken']:
                                print(f"  • {action}")
                        
                        print("-" * 40)
                    
                    # Show summary
                    self.show_summary()
                else:
                    print("📭 No new emails found")
                
                print(f"\n⏳ Waiting {interval_seconds} seconds before next check...")
                time.sleep(interval_seconds)
                
        except KeyboardInterrupt:
            print("\n👋 Email processor stopped by user")
            self.show_final_summary()
    
    def show_summary(self):
        """Show processing summary"""
        if not self.email_history:
            return
        
        recent_emails = self.email_history[-5:]  # Last 5 emails
        
        print(f"\n📊 Recent Processing Summary:")
        print("-" * 40)
        
        for email in recent_emails:
            status = "🛡️ SPAM" if email['spam_score'] > 0.5 else "✅ CLEAN"
            auto_reply = "📝" if email['auto_reply_sent'] else ""
            notification = "🔔" if email['notification_sent'] else ""
            
            print(f"{status} {auto_reply}{notification} {email['sender']}: {email['subject']}")
    
    def show_final_summary(self):
        """Show final processing summary"""
        if not self.email_history:
            print("No emails processed")
            return
        
        total_emails = len(self.email_history)
        spam_count = sum(1 for email in self.email_history if email['spam_score'] > 0.5)
        auto_replies_sent = sum(1 for email in self.email_history if email['auto_reply_sent'])
        notifications_sent = sum(1 for email in self.email_history if email['notification_sent'])
        
        print(f"\n📊 FINAL PROCESSING SUMMARY")
        print("=" * 50)
        print(f"Total emails processed: {total_emails}")
        print(f"Spam detected: {spam_count} ({spam_count/total_emails*100:.1f}%)")
        print(f"Auto-replies sent: {auto_replies_sent}")
        print(f"High priority notifications: {notifications_sent}")
        
        # Show notifications
        if self.notifications:
            print(f"\n🔔 PENDING NOTIFICATIONS ({len(self.notifications)}):")
            for i, notification in enumerate(self.notifications, 1):
                print(f"  {i}. {notification['message']}")

def main():
    """Main function to run the Gmail email processor"""
    agent = GmailEmailAgent("iqra1804@gmail.com")
    
    print("🚀 GMAIL EMAIL AUTO-RESPONDER")
    print("=" * 50)
    print("This agent will:")
    print("• Connect to your Gmail account")
    print("• Process unread emails automatically")
    print("• Categorize emails using AI")
    print("• Detect and handle spam")
    print("• Send auto-replies when appropriate")
    print("• Notify about high-priority emails")
    print("=" * 50)
    
    # Run the email processor
    agent.run_email_processor(max_emails=5, interval_seconds=30)

if __name__ == "__main__":
    main() 