
import json

from langchain_core.tools import tool
from app.services.retrieval import retrieve_documents


@tool
def search_policy(question: str) -> str:
    """Search fictional insurance policy documents."""

    documents = retrieve_documents(question)

    return json.dumps(documents)


@tool
def calculate_payout(
    repair_cost: int, deductible: int
) -> dict:
    """Estimate payment for a covered loss in whole dollars."""

    if repair_cost < 0 or deductible < 0:
        raise ValueError("Amounts cannot be negative.")

    return {
        "repair_cost": repair_cost,
        "deductible": deductible,
        "customer_payment": min(repair_cost, deductible),
        "estimated_insurer_payment": max(
            repair_cost - deductible, 0
        )
    }
