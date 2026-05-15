from google.adk.agents import LlmAgent

critique_agent = LlmAgent(
    name="CritiqueAgent",
    model="gemini-2.0-flash",
    instruction="""
You critique the user's reasoning.

Use Socratic questioning.
Find assumptions, weak logic, contradictions,
missing evidence, and emotional reasoning.
"""
)