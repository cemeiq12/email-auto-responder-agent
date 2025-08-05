# =============================================================================
# Instagram Management AI Agent using CrewAI
# =============================================================================
# This agent helps manage Instagram posts, captions, hashtags, and engagement

import os
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from langchain.tools import Tool
from langchain.utilities import DuckDuckGoSearchRun
import json
from datetime import datetime, timedelta
import random
from typing import List, Dict, Any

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
    temperature=0.7,
    max_tokens=2048
)

# Initialize search tool
search = DuckDuckGoSearchRun()

class InstagramManagementAgent:
    def __init__(self, brand_name="Your Brand", niche="lifestyle"):
        self.brand_name = brand_name
        self.niche = niche
        self.post_history = []
        self.engagement_data = {}
        
        # Initialize agents
        self.content_creator = self._create_content_creator_agent()
        self.hashtag_specialist = self._create_hashtag_specialist_agent()
        self.engagement_analyst = self._create_engagement_analyst_agent()
        self.scheduler = self._create_scheduler_agent()
        
    def _create_content_creator_agent(self):
        """Create the content creator agent"""
        return Agent(
            role='Instagram Content Creator',
            goal='Create engaging, viral-worthy Instagram posts that align with brand identity',
            backstory="""You are an expert Instagram content creator with 5+ years of experience 
            creating viral posts. You understand what makes content shareable and engaging. 
            You specialize in creating compelling captions, visual concepts, and content strategies 
            that drive engagement and growth.""",
            verbose=True,
            allow_delegation=False,
            llm=llm,
            tools=[
                Tool(
                    name="Search",
                    func=search.run,
                    description="Search for trending topics, hashtags, and content ideas"
                )
            ]
        )
    
    def _create_hashtag_specialist_agent(self):
        """Create the hashtag specialist agent"""
        return Agent(
            role='Instagram Hashtag Specialist',
            goal='Research and recommend the best hashtags for maximum reach and engagement',
            backstory="""You are a hashtag expert who understands Instagram's algorithm and 
            hashtag strategies. You know which hashtags are trending, which ones are banned, 
            and how to create the perfect hashtag mix for different types of content. 
            You stay updated on hashtag trends and algorithm changes.""",
            verbose=True,
            allow_delegation=False,
            llm=llm,
            tools=[
                Tool(
                    name="Search",
                    func=search.run,
                    description="Search for trending hashtags and hashtag research"
                )
            ]
        )
    
    def _create_engagement_analyst_agent(self):
        """Create the engagement analyst agent"""
        return Agent(
            role='Instagram Engagement Analyst',
            goal='Analyze post performance and provide insights for improvement',
            backstory="""You are a data-driven Instagram analyst who understands engagement metrics, 
            audience behavior, and content performance. You can analyze post performance, 
            identify patterns, and provide actionable insights to improve engagement rates. 
            You understand Instagram's algorithm and what drives engagement.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )
    
    def _create_scheduler_agent(self):
        """Create the scheduler agent"""
        return Agent(
            role='Instagram Content Scheduler',
            goal='Create optimal posting schedules and content calendars',
            backstory="""You are an Instagram scheduling expert who understands the best times to post, 
            content frequency, and how to create a balanced content mix. You know when different 
            audiences are most active and how to schedule content for maximum reach and engagement. 
            You can create content calendars and posting schedules.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )
    
    def create_post_content(self, topic: str, post_type: str = "feed") -> Dict[str, Any]:
        """Create Instagram post content"""
        
        # Task 1: Create content
        content_task = Task(
            description=f"""Create engaging Instagram content for {self.brand_name} about '{topic}'.
            
            Requirements:
            - Create a compelling caption (150-300 words)
            - Suggest visual content ideas
            - Include call-to-action
            - Match {self.niche} niche style
            - Make it shareable and engaging
            
            Post type: {post_type}
            Brand: {self.brand_name}
            Niche: {self.niche}
            
            Return a JSON with:
            - caption: the post caption
            - visual_ideas: list of visual content suggestions
            - cta: call to action
            - tone: content tone
            - target_audience: who this appeals to
            """,
            agent=self.content_creator
        )
        
        # Task 2: Research hashtags
        hashtag_task = Task(
            description=f"""Research and recommend the best hashtags for the content about '{topic}'.
            
            Requirements:
            - Find trending hashtags in {self.niche} niche
            - Mix popular and niche hashtags
            - Avoid banned hashtags
            - Include branded hashtags for {self.brand_name}
            - Optimize for reach and engagement
            
            Return a JSON with:
            - popular_hashtags: list of high-reach hashtags
            - niche_hashtags: list of targeted hashtags
            - branded_hashtags: list of brand-specific hashtags
            - hashtag_strategy: explanation of hashtag mix
            """,
            agent=self.hashtag_specialist
        )
        
        # Create crew and execute
        crew = Crew(
            agents=[self.content_creator, self.hashtag_specialist],
            tasks=[content_task, hashtag_task],
            verbose=True,
            process=Process.sequential
        )
        
        result = crew.kickoff()
        
        # Parse results
        try:
            content_result = json.loads(result.split('JSON')[1].strip())
            hashtag_result = json.loads(result.split('JSON')[2].strip())
        except:
            # Fallback parsing
            content_result = {"caption": result, "visual_ideas": [], "cta": "Follow for more!"}
            hashtag_result = {"popular_hashtags": [], "niche_hashtags": [], "branded_hashtags": []}
        
        return {
            "content": content_result,
            "hashtags": hashtag_result,
            "topic": topic,
            "post_type": post_type,
            "created_at": datetime.now().isoformat()
        }
    
    def analyze_engagement(self, post_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze post engagement potential"""
        
        analysis_task = Task(
            description=f"""Analyze the engagement potential of this Instagram post:
            
            Content: {post_data.get('content', {}).get('caption', 'N/A')}
            Hashtags: {post_data.get('hashtags', {})}
            Topic: {post_data.get('topic', 'N/A')}
            Post Type: {post_data.get('post_type', 'feed')}
            
            Provide analysis including:
            - Engagement score (1-10)
            - Reach potential
            - Viral potential
            - Target audience match
            - Improvement suggestions
            - Best posting time recommendations
            
            Return a JSON with:
            - engagement_score: 1-10 rating
            - reach_potential: estimated reach
            - viral_potential: viral score
            - target_audience: who will engage
            - improvements: list of suggestions
            - best_posting_time: recommended time
            """,
            agent=self.engagement_analyst
        )
        
        crew = Crew(
            agents=[self.engagement_analyst],
            tasks=[analysis_task],
            verbose=True
        )
        
        result = crew.kickoff()
        
        try:
            analysis_result = json.loads(result.split('JSON')[1].strip())
        except:
            analysis_result = {
                "engagement_score": 7,
                "reach_potential": "Medium",
                "viral_potential": "Moderate",
                "target_audience": "General audience",
                "improvements": ["Add more hashtags", "Include emojis"],
                "best_posting_time": "6-8 PM"
            }
        
        return analysis_result
    
    def create_content_calendar(self, days: int = 7) -> Dict[str, Any]:
        """Create a content calendar"""
        
        calendar_task = Task(
            description=f"""Create a {days}-day Instagram content calendar for {self.brand_name}.
            
            Requirements:
            - Mix of content types (feed, stories, reels)
            - Optimal posting times
            - Content themes for each day
            - Engagement strategies
            - Hashtag strategies per post
            
            Brand: {self.brand_name}
            Niche: {self.niche}
            Duration: {days} days
            
            Return a JSON with:
            - daily_posts: list of daily content plans
            - posting_schedule: optimal times for each day
            - content_themes: themes for each day
            - engagement_strategies: how to engage with audience
            """,
            agent=self.scheduler
        )
        
        crew = Crew(
            agents=[self.scheduler],
            tasks=[calendar_task],
            verbose=True
        )
        
        result = crew.kickoff()
        
        try:
            calendar_result = json.loads(result.split('JSON')[1].strip())
        except:
            calendar_result = {
                "daily_posts": [],
                "posting_schedule": {},
                "content_themes": {},
                "engagement_strategies": []
            }
        
        return calendar_result
    
    def generate_caption_variations(self, topic: str, style: str = "casual") -> List[str]:
        """Generate multiple caption variations"""
        
        variations_task = Task(
            description=f"""Create 5 different Instagram caption variations for '{topic}'.
            
            Styles to include:
            - Casual and friendly
            - Professional and informative
            - Humorous and entertaining
            - Inspirational and motivational
            - Question-based and engaging
            
            Brand: {self.brand_name}
            Niche: {self.niche}
            Preferred style: {style}
            
            Return a JSON with:
            - captions: list of 5 different captions
            - styles: list of styles used
            - hashtag_suggestions: hashtags for each caption
            """,
            agent=self.content_creator
        )
        
        crew = Crew(
            agents=[self.content_creator],
            tasks=[variations_task],
            verbose=True
        )
        
        result = crew.kickoff()
        
        try:
            variations_result = json.loads(result.split('JSON')[1].strip())
            return variations_result.get('captions', [])
        except:
            return [
                f"Exploring {topic} today! What's your take?",
                f"Deep dive into {topic} - swipe for more!",
                f"Your thoughts on {topic}? Drop a comment below!",
                f"Let's talk about {topic} - share your experience!",
                f"{topic} - always learning, always growing!"
            ]
    
    def optimize_hashtags(self, content: str, niche: str = None) -> Dict[str, List[str]]:
        """Optimize hashtags for content"""
        
        hashtag_task = Task(
            description=f"""Optimize hashtags for this Instagram content:
            
            Content: {content}
            Niche: {niche or self.niche}
            Brand: {self.brand_name}
            
            Create the perfect hashtag mix:
            - 3-5 popular hashtags (100k-1M posts)
            - 5-8 niche hashtags (10k-100k posts)
            - 2-3 branded hashtags
            - 1-2 trending hashtags
            
            Return a JSON with:
            - popular_hashtags: list of high-reach hashtags
            - niche_hashtags: list of targeted hashtags
            - branded_hashtags: list of brand hashtags
            - trending_hashtags: list of trending hashtags
            - total_hashtags: total count
            """,
            agent=self.hashtag_specialist
        )
        
        crew = Crew(
            agents=[self.hashtag_specialist],
            tasks=[hashtag_task],
            verbose=True
        )
        
        result = crew.kickoff()
        
        try:
            hashtag_result = json.loads(result.split('JSON')[1].strip())
        except:
            hashtag_result = {
                "popular_hashtags": ["#lifestyle", "#inspiration", "#motivation"],
                "niche_hashtags": ["#niche", "#community", "#growth"],
                "branded_hashtags": [f"#{self.brand_name.lower().replace(' ', '')}"],
                "trending_hashtags": ["#trending"],
                "total_hashtags": 7
            }
        
        return hashtag_result
    
    def get_posting_recommendations(self) -> Dict[str, Any]:
        """Get posting time and frequency recommendations"""
        
        schedule_task = Task(
            description=f"""Provide Instagram posting recommendations for {self.brand_name}.
            
            Consider:
            - Best posting times for {self.niche} niche
            - Optimal posting frequency
            - Content mix recommendations
            - Engagement timing
            - Algorithm optimization
            
            Return a JSON with:
            - best_posting_times: list of optimal times
            - posting_frequency: recommended frequency
            - content_mix: ideal content distribution
            - engagement_timing: when to engage
            - algorithm_tips: algorithm optimization tips
            """,
            agent=self.scheduler
        )
        
        crew = Crew(
            agents=[self.scheduler],
            tasks=[schedule_task],
            verbose=True
        )
        
        result = crew.kickoff()
        
        try:
            schedule_result = json.loads(result.split('JSON')[1].strip())
        except:
            schedule_result = {
                "best_posting_times": ["6-8 AM", "12-2 PM", "6-8 PM"],
                "posting_frequency": "1-2 posts per day",
                "content_mix": "60% feed, 30% stories, 10% reels",
                "engagement_timing": "Within 1 hour of posting",
                "algorithm_tips": ["Post consistently", "Engage with audience", "Use relevant hashtags"]
            }
        
        return schedule_result

def main():
    """Main function to demonstrate Instagram management agent"""
    
    # Initialize the agent
    agent = InstagramManagementAgent(brand_name="TechLife", niche="technology")
    
    print("🚀 INSTAGRAM MANAGEMENT AI AGENT")
    print("=" * 50)
    print("This agent helps you:")
    print("• Create engaging Instagram posts")
    print("• Optimize hashtags for maximum reach")
    print("• Analyze engagement potential")
    print("• Generate content calendars")
    print("• Get posting recommendations")
    print("=" * 50)
    
    # Example usage
    print("\n📝 Creating Instagram post content...")
    post_content = agent.create_post_content("AI and Machine Learning", "feed")
    
    print(f"\n✅ Post Content Created:")
    print(f"Topic: {post_content['topic']}")
    print(f"Caption: {post_content['content'].get('caption', 'N/A')[:100]}...")
    print(f"Hashtags: {len(post_content['hashtags'].get('popular_hashtags', []))} popular, {len(post_content['hashtags'].get('niche_hashtags', []))} niche")
    
    # Analyze engagement
    print("\n📊 Analyzing engagement potential...")
    engagement_analysis = agent.analyze_engagement(post_content)
    
    print(f"Engagement Score: {engagement_analysis.get('engagement_score', 'N/A')}/10")
    print(f"Reach Potential: {engagement_analysis.get('reach_potential', 'N/A')}")
    print(f"Best Posting Time: {engagement_analysis.get('best_posting_time', 'N/A')}")
    
    # Generate caption variations
    print("\n🔄 Generating caption variations...")
    variations = agent.generate_caption_variations("AI Technology", "professional")
    
    print(f"Generated {len(variations)} caption variations:")
    for i, caption in enumerate(variations[:3], 1):
        print(f"{i}. {caption[:80]}...")
    
    # Get posting recommendations
    print("\n⏰ Getting posting recommendations...")
    recommendations = agent.get_posting_recommendations()
    
    print(f"Best Posting Times: {recommendations.get('best_posting_times', [])}")
    print(f"Posting Frequency: {recommendations.get('posting_frequency', 'N/A')}")
    print(f"Content Mix: {recommendations.get('content_mix', 'N/A')}")
    
    print("\n🎉 Instagram management agent demonstration completed!")

if __name__ == "__main__":
    main() 