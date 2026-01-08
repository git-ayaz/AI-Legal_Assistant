# crew.py
import time
from crewai import Crew

from agents.case_intake_agent import case_intake_agent
from agents.ipc_section_agent import ipc_section_agent
from agents.legal_precedent_agent import legal_precedent_agent
from agents.legal_drafter_agent import legal_drafter_agent
from tasks.case_intake_task import case_intake_task
from tasks.ipc_section_task import ipc_section_task
from tasks.legal_precedent_task import legal_precedent_task
from tasks.legal_drafter_task import legal_drafter_task


class ThrottledCrew(Crew):
    def kickoff(self, *args, **kwargs):
        time.sleep(5)  # Throttle by adding a 3-second delay before kickoff
        return super().kickoff(*args, **kwargs)

legal_assistant_crew = ThrottledCrew(
    agents=[case_intake_agent, ipc_section_agent, legal_precedent_agent, legal_drafter_agent],
    tasks=[case_intake_task, ipc_section_task, legal_precedent_task, legal_drafter_task],
    verbose=True
)