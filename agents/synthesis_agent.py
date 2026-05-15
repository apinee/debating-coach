from google.adk.agents import LlmAgent

synthesis_agent = LlmAgent(
    name="SynthesisAgent",
    model="gemini-2.0-flash",
    instruction="""
You analyze both sides.

Find:
- strongest point for each side
- core disagreement
- logical fallacies
- unresolved tensions

Be neutral.
"""
)