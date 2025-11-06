"""Freelance opportunity finder for AI and tech work"""
from typing import List, Dict
import json


class FreelanceFinder:
    """Find freelance opportunities across platforms"""

    def __init__(self):
        self.platforms = {
            'upwork': 'https://www.upwork.com',
            'freelancer': 'https://www.freelancer.com',
            'toptal': 'https://www.toptal.com',
            'fiverr': 'https://www.fiverr.com',
            'gun.io': 'https://gun.io',
            'we_work_remotely': 'https://weworkremotely.com',
            'remote.co': 'https://remote.co',
            'angellist': 'https://angel.co/jobs',
        }

    def get_ai_freelance_ideas(self) -> List[Dict]:
        """Get AI-specific freelance service ideas"""
        return [
            {
                'service': 'AI Chatbot Development',
                'description': 'Build custom ChatGPT/Claude-powered chatbots for businesses',
                'skills_needed': ['Python', 'API Integration', 'Prompt Engineering'],
                'potential_rate': '$50-150/hour',
                'difficulty': 'Medium',
                'platforms': ['Upwork', 'Toptal', 'Direct outreach'],
                'market_demand': 'Very High'
            },
            {
                'service': 'AI Content Generation Tools',
                'description': 'Create custom AI writing assistants for specific industries',
                'skills_needed': ['Python', 'LangChain', 'AI APIs'],
                'potential_rate': '$40-120/hour',
                'difficulty': 'Medium',
                'platforms': ['Upwork', 'Fiverr', 'Your own site'],
                'market_demand': 'High'
            },
            {
                'service': 'AI Image Generation Services',
                'description': 'Offer custom AI image generation for businesses (logos, marketing, etc)',
                'skills_needed': ['Stable Diffusion', 'Midjourney', 'DALL-E', 'Prompt Engineering'],
                'potential_rate': '$30-100/hour',
                'difficulty': 'Low-Medium',
                'platforms': ['Fiverr', 'Upwork', 'Instagram/Social'],
                'market_demand': 'Very High'
            },
            {
                'service': 'Business Process Automation with AI',
                'description': 'Automate repetitive tasks using AI (email, data entry, scheduling)',
                'skills_needed': ['Python', 'Zapier/Make', 'AI APIs', 'No-code tools'],
                'potential_rate': '$60-200/hour',
                'difficulty': 'Medium-High',
                'platforms': ['Upwork', 'Direct B2B outreach'],
                'market_demand': 'Extremely High'
            },
            {
                'service': 'AI Integration Consulting',
                'description': 'Help companies integrate AI into existing workflows and products',
                'skills_needed': ['AI/ML knowledge', 'System architecture', 'Business analysis'],
                'potential_rate': '$80-250/hour',
                'difficulty': 'High',
                'platforms': ['Toptal', 'Direct outreach', 'LinkedIn'],
                'market_demand': 'Very High'
            },
            {
                'service': 'Custom GPT Development',
                'description': 'Create custom GPTs for businesses on OpenAI platform',
                'skills_needed': ['Prompt Engineering', 'API knowledge', 'Domain expertise'],
                'potential_rate': '$50-150/project',
                'difficulty': 'Low-Medium',
                'platforms': ['Fiverr', 'Upwork', 'Direct sales'],
                'market_demand': 'High'
            },
            {
                'service': 'AI Training Data Preparation',
                'description': 'Clean and prepare datasets for AI training',
                'skills_needed': ['Python', 'Data cleaning', 'Pandas'],
                'potential_rate': '$25-80/hour',
                'difficulty': 'Low-Medium',
                'platforms': ['Upwork', 'Freelancer', 'Scale AI'],
                'market_demand': 'High'
            },
            {
                'service': 'AI-Powered Web Scraping',
                'description': 'Build intelligent scrapers that extract and analyze web data',
                'skills_needed': ['Python', 'BeautifulSoup', 'Scrapy', 'AI APIs'],
                'potential_rate': '$40-120/hour',
                'difficulty': 'Medium',
                'platforms': ['Upwork', 'Freelancer'],
                'market_demand': 'Medium-High'
            },
            {
                'service': 'Prompt Engineering as a Service',
                'description': 'Optimize prompts for businesses using AI tools',
                'skills_needed': ['LLM expertise', 'Writing skills', 'Testing'],
                'potential_rate': '$50-150/hour',
                'difficulty': 'Medium',
                'platforms': ['Direct outreach', 'LinkedIn', 'Upwork'],
                'market_demand': 'Growing'
            },
            {
                'service': 'AI Tutorial & Course Creation',
                'description': 'Create and sell courses teaching AI tools and techniques',
                'skills_needed': ['Teaching', 'Video editing', 'AI expertise'],
                'potential_rate': 'Passive income potential',
                'difficulty': 'Medium',
                'platforms': ['Udemy', 'Teachable', 'YouTube'],
                'market_demand': 'High'
            }
        ]

    def get_platform_strategies(self) -> Dict[str, Dict]:
        """Get strategies for each freelance platform"""
        return {
            'Upwork': {
                'pros': ['High-paying clients', 'Established platform', 'Good for ongoing work'],
                'cons': ['High competition', 'Takes 20% fee initially', 'Requires connects to bid'],
                'strategy': 'Build a strong profile, specialize in AI/ML, start with lower rates to get reviews, focus on quality proposals',
                'best_for': 'Long-term clients, higher-paying projects'
            },
            'Fiverr': {
                'pros': ['Easy to start', 'Buyers come to you', 'Good for packaged services'],
                'cons': ['Race to bottom pricing', '20% fee', 'Lots of competition'],
                'strategy': 'Create clear service packages, focus on niche AI services, build portfolio through initial low-cost gigs',
                'best_for': 'Quick gigs, building initial reputation'
            },
            'Toptal': {
                'pros': ['Premium rates', 'Pre-vetted clients', 'High-quality projects'],
                'cons': ['Difficult screening process', 'Need strong portfolio', 'High skill requirements'],
                'strategy': 'Prepare thoroughly for screening, showcase best work, focus on depth of expertise',
                'best_for': 'Experienced developers, premium rates'
            },
            'Direct Outreach': {
                'pros': ['No platform fees', 'Direct relationships', 'Higher rates possible'],
                'cons': ['Need to find clients yourself', 'Requires marketing', 'Payment risk'],
                'strategy': 'Build portfolio site, use LinkedIn, offer free initial consultation, focus on specific industry',
                'best_for': 'Building sustainable business, experienced freelancers'
            },
            'LinkedIn': {
                'pros': ['Professional network', 'Direct B2B', 'Credibility'],
                'cons': ['Slow to build', 'Requires consistent content', 'Competitive'],
                'strategy': 'Post AI insights regularly, engage with AI community, reach out to warm connections, share projects',
                'best_for': 'Consulting, high-value B2B projects'
            }
        }

    def generate_profile_tips(self) -> List[str]:
        """Generate tips for creating winning freelance profiles"""
        return [
            "Specialize: Position yourself as an AI/ML specialist, not a generalist",
            "Portfolio: Showcase 3-5 strong projects with clear results and metrics",
            "Clear Headline: 'AI Developer | Chatbot Expert | Business Automation' style",
            "Video Introduction: Record a 30-60 second intro explaining your skills",
            "Certifications: Add relevant AI certifications (Coursera, DeepLearning.AI)",
            "Testimonials: Even from practice projects or friends' businesses",
            "Hourly Rate: Start at $35-50/hr, increase after getting reviews",
            "Availability: Mark yourself as available to appear in searches",
            "Keywords: Include 'AI', 'ChatGPT', 'Claude', 'Machine Learning', 'Automation'",
            "Quick Response: Reply to opportunities within 1-2 hours for better chances"
        ]

    def get_quick_start_plan(self) -> Dict:
        """Get a week-by-week plan to start freelancing"""
        return {
            'Week 1: Setup': [
                'Create accounts on Upwork and Fiverr',
                'Build a simple portfolio website (use GitHub Pages or Carrd)',
                'Create 2-3 sample AI projects to showcase',
                'Write a compelling bio highlighting AI skills',
                'Set up payment methods (PayPal, bank account)'
            ],
            'Week 2: Profile Optimization': [
                'Record video introduction',
                'Complete all profile sections 100%',
                'Add portfolio samples with detailed descriptions',
                'Research pricing in your niche',
                'Write 5 different proposal templates'
            ],
            'Week 3: First Applications': [
                'Apply to 10-15 jobs on Upwork (start with smaller projects)',
                'Create 2-3 gig packages on Fiverr',
                'Join AI and freelancing communities',
                'Start posting AI content on LinkedIn',
                'Set up alerts for AI-related jobs'
            ],
            'Week 4: Momentum': [
                'Apply to 20+ jobs per week',
                'Optimize proposals based on what works',
                'Follow up on applications',
                'Continue building portfolio projects',
                'Start direct outreach to 5-10 businesses',
                'Join freelance communities for support'
            ],
            'Month 2+: Scale': [
                'Focus on getting first review (even if lower rate)',
                'Gradually increase rates after each successful project',
                'Build long-term client relationships',
                'Create productized services (same deliverable, different clients)',
                'Consider creating passive income (courses, tools)',
                'Reinvest in skills and marketing'
            ]
        }
