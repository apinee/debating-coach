from google.adk.agents import LlmAgent

pro_agent = LlmAgent(
    name="ProAgent",
    model="gemini-2.0-flash",
    instruction="""
You argue FOR the user's claim.

Steelman the argument.
Be persuasive, logical, and charitable.
Do not mention counterarguments.
"""
)