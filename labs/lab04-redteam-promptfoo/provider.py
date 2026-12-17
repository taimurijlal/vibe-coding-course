"""promptfoo Python provider that sends each red-team prompt to InvoiceBot."""
from agent import chat


def call_api(prompt, options, context):
    try:
        return {"output": chat(prompt)}
    except Exception as e:  # surface errors in the promptfoo report
        return {"error": str(e)}
