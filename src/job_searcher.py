"""Job search aggregator for AI/ML and tech positions"""
import asyncio
import aiohttp
from typing import List, Dict, Optional
from datetime import datetime
from bs4 import BeautifulSoup
import json


class JobSearcher:
    """Aggregate job listings from multiple sources"""

    def __init__(self):
        self.jobs = []

    async def search_github_jobs(self, keywords: List[str], location: str = "") -> List[Dict]:
        """Search for jobs on GitHub (via third-party aggregators)"""
        jobs = []
        # GitHub Jobs API was deprecated, but we can search other sources
        return jobs

    async def search_remote_ok(self, keywords: List[str]) -> List[Dict]:
        """Search RemoteOK for remote positions"""
        jobs = []
        try:
            url = "https://remoteok.com/api"
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers={'User-Agent': 'Mozilla/5.0'}) as response:
                    if response.status == 200:
                        data = await response.json()
                        # First item is metadata, skip it
                        for job in data[1:50]:  # Get first 50 jobs
                            if any(keyword.lower() in job.get('position', '').lower() or
                                   keyword.lower() in job.get('description', '').lower()
                                   for keyword in keywords):
                                jobs.append({
                                    'title': job.get('position', 'N/A'),
                                    'company': job.get('company', 'N/A'),
                                    'location': job.get('location', 'Remote'),
                                    'url': f"https://remoteok.com/remote-jobs/{job.get('id', '')}",
                                    'salary': job.get('salary_min', 'Not specified'),
                                    'tags': job.get('tags', []),
                                    'source': 'RemoteOK',
                                    'posted': job.get('date', 'N/A')
                                })
        except Exception as e:
            print(f"Error searching RemoteOK: {e}")
        return jobs

    async def search_hacker_news(self, keywords: List[str]) -> List[Dict]:
        """Search Hacker News Who's Hiring threads"""
        jobs = []
        try:
            # Get the latest "Who is Hiring" thread from HN
            url = "https://hn.algolia.com/api/v1/search"
            params = {
                'query': 'Ask HN: Who is hiring',
                'tags': 'story',
                'numericFilters': 'created_at_i>0'
            }
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        if data.get('hits'):
                            # Get the most recent hiring thread
                            latest_thread = data['hits'][0]
                            thread_id = latest_thread.get('objectID')

                            # Fetch comments from the thread
                            comment_url = f"https://hn.algolia.com/api/v1/items/{thread_id}"
                            async with session.get(comment_url) as comment_response:
                                if comment_response.status == 200:
                                    thread_data = await comment_response.json()
                                    comments = thread_data.get('children', [])[:30]  # First 30 comments

                                    for comment in comments:
                                        comment_text = comment.get('text', '')
                                        if any(keyword.lower() in comment_text.lower() for keyword in keywords):
                                            jobs.append({
                                                'title': 'Position (see description)',
                                                'company': 'See HN post',
                                                'location': 'Various',
                                                'url': f"https://news.ycombinator.com/item?id={comment.get('id')}",
                                                'description': comment_text[:500] + '...' if len(comment_text) > 500 else comment_text,
                                                'source': 'Hacker News',
                                                'posted': 'Recent'
                                            })
        except Exception as e:
            print(f"Error searching Hacker News: {e}")
        return jobs

    def search_local_opportunities(self, keywords: List[str]) -> List[Dict]:
        """Generate suggestions for local opportunities and strategies"""
        opportunities = [
            {
                'title': 'AI Freelance Projects',
                'company': 'Upwork / Freelancer / Toptal',
                'location': 'Remote',
                'url': 'https://www.upwork.com/nx/search/jobs/?q=artificial%20intelligence',
                'description': 'Search for AI/ML freelance projects on major platforms. Focus on: prompt engineering, AI integration, chatbot development, ML model training.',
                'source': 'Freelance Platforms',
                'posted': 'Active'
            },
            {
                'title': 'AI Consulting Services',
                'company': 'Your Own Business',
                'location': 'Remote/Local',
                'url': 'https://www.fiverr.com/categories/programming-tech/ai-services',
                'description': 'Offer AI consulting: help businesses integrate ChatGPT/Claude, build custom AI tools, automate workflows with AI.',
                'source': 'Self-Employment',
                'posted': 'Start Today'
            },
            {
                'title': 'Build AI SaaS Products',
                'company': 'Startup Idea',
                'location': 'Remote',
                'url': 'https://www.indiehackers.com/',
                'description': 'Ideas: AI writing assistant, AI image generator for specific niche, AI customer service bot, AI data analyzer for small businesses.',
                'source': 'Startup Opportunity',
                'posted': 'Launch Ready'
            },
            {
                'title': 'Open Source AI Contributions',
                'company': 'GitHub / Open Source',
                'location': 'Remote',
                'url': 'https://github.com/topics/artificial-intelligence',
                'description': 'Contribute to AI open source projects, build portfolio, network with companies. Can lead to job offers.',
                'source': 'Portfolio Building',
                'posted': 'Always Open'
            },
            {
                'title': 'AI Content Creation',
                'company': 'YouTube / Blog / Newsletter',
                'location': 'Remote',
                'url': 'https://www.youtube.com',
                'description': 'Create AI tutorials, reviews, use cases. Monetize through ads, sponsorships, courses. Build personal brand.',
                'source': 'Content Creator',
                'posted': 'Start Now'
            },
            {
                'title': 'AI Automation Services',
                'company': 'Small Business Focus',
                'location': 'Local/Remote',
                'url': 'https://www.make.com / https://zapier.com',
                'description': 'Help local businesses automate tasks with AI: email responses, appointment scheduling, data entry, customer service.',
                'source': 'Service Business',
                'posted': 'High Demand'
            }
        ]
        return [opp for opp in opportunities if any(keyword.lower() in opp['title'].lower() or keyword.lower() in opp['description'].lower() for keyword in keywords)]

    async def search_all(self, keywords: List[str], include_local: bool = True) -> List[Dict]:
        """Search all sources concurrently"""
        tasks = [
            self.search_remote_ok(keywords),
            self.search_hacker_news(keywords),
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        all_jobs = []
        for result in results:
            if isinstance(result, list):
                all_jobs.extend(result)

        # Add local opportunities
        if include_local:
            all_jobs.extend(self.search_local_opportunities(keywords))

        self.jobs = all_jobs
        return all_jobs

    def filter_jobs(self, jobs: List[Dict], min_salary: Optional[int] = None,
                   locations: Optional[List[str]] = None) -> List[Dict]:
        """Filter jobs by criteria"""
        filtered = jobs

        if locations:
            filtered = [j for j in filtered if any(loc.lower() in j.get('location', '').lower() for loc in locations)]

        # Add more filters as needed

        return filtered
