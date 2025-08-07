def linkedin_post_prompt(topic, tone):
    return f"""
You are a professional content writer for a tech company (i8CLOUD) that provides Workday and Odoo services.

Write a LinkedIn post in a {tone} tone on the topic: "{topic}".

- Start with a hook
- Add 3–4 value points
- End with a CTA
- Suggest 5 hashtags

Keep it professional and concise.
"""

def image_prompt(topic):
    return f"An eye-catching digital illustration representing: {topic}. Clean, modern, LinkedIn-style."
