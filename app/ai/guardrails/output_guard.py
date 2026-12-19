from app.ai.guardrails.input_guard import GuardrailViolation


def validate_output(
    response: str,
    protected_values: tuple[str, ...] = ()
) -> str:

    if not response.strip():
        raise GuardrailViolation(
            "Empty response received from the model."
        )

    for value in protected_values:
        if value and value in response:
            raise GuardrailViolation(
                "Sensitive information detected."
            )

    return response