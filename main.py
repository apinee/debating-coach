import asyncio
from dotenv import load_dotenv

from google.adk.agents import SequentialAgent, ParallelAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from agents.pro_agent import pro_agent
from agents.con_agent import con_agent
from agents.synthesis_agent import synthesis_agent

load_dotenv()

parallel_stage = ParallelAgent(
    name="DebateStage",
    sub_agents=[
        pro_agent,
        con_agent
    ]
)

root_agent = SequentialAgent(
    name="DebateCoach",
    sub_agents=[
        parallel_stage,
        synthesis_agent
    ]
)

async def main():
    claim = input("Enter a claim: ")

    app_name = "debate_coach"
    user_id = "local_user"
    session_id = "local_session"

    session_service = InMemorySessionService()
    await session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id,
    )

    runner = Runner(
        app_name=app_name,
        agent=root_agent,
        session_service=session_service,
    )
    user_message = types.Content(
        role="user",
        parts=[types.Part(text=claim)],
    )

    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=user_message,
    ):
        if event.content is not None:
            for part in event.content.parts or []:
                if part.text:
                    print(part.text)

asyncio.run(main())
