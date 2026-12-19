from app.ai.llm.factory import get_llm
from app.ai.prompts.cricket_prompt import cricket_prompt
from app.ai.guardrails.input_guard import validate_input
from app.ai.guardrails.output_guard import validate_output
from app.core.config import get_settings


class ChatService:

    async def ask(self, question: str) -> str:

        question = validate_input(question)

        llm = get_llm()

        chain = cricket_prompt | llm

        response = await chain.ainvoke({
            "question": question
        })

        content = response.content

        if isinstance(content, list):
            content = "\n".join(
                block.get("text", "")
                for block in content
                if isinstance(block, dict)
                and block.get("type") == "text"
            )

        settings = get_settings()

        return validate_output(
            content,
            protected_values=(
                settings.anthropic_api_key.get_secret_value(),
            )
        )