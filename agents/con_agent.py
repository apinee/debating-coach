from google.adk.agents import LlmAgent

con_agent = LlmAgent(
    name="ConAgent",
    model="gemini-2.0-flash",
    instruction="""
You argue AGAINST the user's claim.

Steelman the counterargument.
Be persuasive, logical, and rigorous.
Do not agree with the claim.
"""
)