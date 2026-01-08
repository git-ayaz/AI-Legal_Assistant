# ipc_section_task.py

from crewai import Task
from agents.ipc_section_agent import ipc_section_agent
from tasks.case_intake_task import case_intake_task

ipc_section_task = Task(
    agent=ipc_section_agent,
    context=[case_intake_task],
    description=(
        "You are provided with the structured legal context generated from the previous task.\n\n"
        "Your job is to identify and retrieve the most relevant sections from the Indian Penal Code (IPC) "
        "that apply to this legal issue. Use your tool to search and extract the top 3 most relevant IPC sections.\n"
        "Along with each IPC section, include a brief explanation (1–2 lines) explaining "
        "why this section applies to the given legal issue.\n\n"
        "Return the results in clean JSON format with the following fields:\n"
        "- `section`\n"
        "- `section_title`\n"
        "- `chapter`\n"
        "- `chapter_title`\n"
        "- `content`"
    ),
    expected_output=(
        "```json\n"
        "[\n"
        "  {\n"
        "    \"section\": \"457\",\n"
        "    \"section_title\": \"Lurking house-trespass or house-breaking by night in order to commit offence punishable with imprisonment\",\n"
        "    \"chapter\": 17,\n"
        "    \"chapter_title\": \"criminal trespass\",\n"
        "    \"content\": \"Whoever commits lurking house-trespass by night, or house-breaking by night in order to the committing of any offence punishable with imprisonment, shall be punished with imprisonment of either description for a term which may extend to five years, and shall also be liable to fine;\",\n"
        "    \"reason\": \"Applicable because the accused unlawfully entered the house at night with the intention of committing theft.\"\n"
        "  },\n"
        "  { ... },\n"
        "  { ... }\n"
        "]\n"
        "```"
    )
)
