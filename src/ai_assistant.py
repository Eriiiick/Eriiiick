"""AI-powered application and cover letter generator"""
import os
from typing import Optional, Dict
from anthropic import Anthropic


class AIAssistant:
    """Generate cover letters, proposals, and applications using AI"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('ANTHROPIC_API_KEY')
        self.client = Anthropic(api_key=self.api_key) if self.api_key else None

    def generate_cover_letter(self, job_title: str, company: str,
                             job_description: str, your_experience: str) -> str:
        """Generate a tailored cover letter"""
        if not self.client:
            return self._generate_template_cover_letter(job_title, company)

        prompt = f"""Generate a professional and compelling cover letter for the following job:

Job Title: {job_title}
Company: {company}
Job Description: {job_description}

My Experience and Skills:
{your_experience}

Write a cover letter that:
1. Shows genuine enthusiasm for the role and company
2. Highlights relevant experience and skills from my background
3. Explains why I'm a great fit for this specific position
4. Is concise (3-4 paragraphs)
5. Has a professional but personable tone
6. Includes specific examples where possible

Do not use overly generic phrases. Make it feel authentic and tailored."""

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1500,
                messages=[{"role": "user", "content": prompt}]
            )
            return message.content[0].text
        except Exception as e:
            print(f"Error generating cover letter: {e}")
            return self._generate_template_cover_letter(job_title, company)

    def generate_freelance_proposal(self, project_description: str,
                                   your_skills: str, rate: str) -> str:
        """Generate a freelance proposal"""
        if not self.client:
            return self._generate_template_proposal(project_description)

        prompt = f"""Generate a winning freelance proposal for this project:

Project Description:
{project_description}

My Skills and Experience:
{your_skills}

My Rate: {rate}

Write a proposal that:
1. Shows I've read and understood the project requirements
2. Explains my relevant experience and approach
3. Highlights why I'm the best choice
4. Is concise and to the point (3-4 paragraphs)
5. Ends with a clear call to action
6. Is friendly but professional

Make it stand out from generic proposals."""

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1200,
                messages=[{"role": "user", "content": prompt}]
            )
            return message.content[0].text
        except Exception as e:
            print(f"Error generating proposal: {e}")
            return self._generate_template_proposal(project_description)

    def optimize_resume_section(self, job_description: str, your_experience: str) -> str:
        """Optimize resume bullet points for a specific job"""
        if not self.client:
            return "API key required for this feature."

        prompt = f"""Based on this job description:
{job_description}

Optimize these experience bullet points to better match the role:
{your_experience}

Provide 5-7 optimized bullet points that:
1. Use action verbs and quantify achievements
2. Highlight skills mentioned in the job description
3. Are concise and impactful
4. Are truthful but framed effectively"""

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1000,
                messages=[{"role": "user", "content": prompt}]
            )
            return message.content[0].text
        except Exception as e:
            return f"Error optimizing resume: {e}"

    def generate_linkedin_post(self, topic: str) -> str:
        """Generate a LinkedIn post to build your brand"""
        if not self.client:
            return "API key required for this feature."

        prompt = f"""Generate an engaging LinkedIn post about: {topic}

The post should:
1. Start with a hook
2. Provide value or insight
3. Be 100-150 words
4. Include a question or call to action
5. Use line breaks for readability
6. Be professional but personable
7. Relate to AI, tech, or professional development"""

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=500,
                messages=[{"role": "user", "content": prompt}]
            )
            return message.content[0].text
        except Exception as e:
            return f"Error generating post: {e}"

    def _generate_template_cover_letter(self, job_title: str, company: str) -> str:
        """Generate a basic template without AI"""
        return f"""Dear Hiring Manager,

I am writing to express my strong interest in the {job_title} position at {company}. With my background in AI and software development, I am excited about the opportunity to contribute to your team.

My experience includes working with various AI technologies, building applications, and solving complex technical problems. I am particularly drawn to this role because it aligns with my passion for leveraging AI to create innovative solutions.

I am confident that my technical skills, problem-solving abilities, and enthusiasm for AI make me a strong candidate for this position. I would welcome the opportunity to discuss how I can contribute to {company}'s success.

Thank you for considering my application. I look forward to hearing from you.

Best regards,
[Your Name]

---
Note: This is a template. For AI-powered personalization, set your ANTHROPIC_API_KEY in .env file.
"""

    def _generate_template_proposal(self, project_description: str) -> str:
        """Generate a basic proposal template without AI"""
        return f"""Hello,

I've reviewed your project and I'm confident I can deliver excellent results. With my experience in AI and software development, I have the skills needed to complete this work successfully.

My approach would be to:
1. Thoroughly understand your requirements
2. Develop a clear implementation plan
3. Deliver high-quality code with documentation
4. Provide revisions until you're satisfied

I'm available to start immediately and maintain clear communication throughout the project.

Looking forward to working with you!

Best regards,
[Your Name]

---
Note: This is a template. For AI-powered personalization, set your ANTHROPIC_API_KEY in .env file.
"""

    def validate_api_key(self) -> bool:
        """Check if API key is configured"""
        return self.api_key is not None and self.api_key != "your_api_key_here"
