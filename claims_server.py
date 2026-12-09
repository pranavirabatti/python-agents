
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Insurance Claims Server")

# Demo claim data
CLAIMS = {
    "CLM-1001": {
        "claim_id": "CLM-1001",
        "customer": "Rahul",
        "policy_status": "Active",
        "claim_amount": 75000,
        "coverage_limit": 100000,
        "documents": [
            "Identity proof",
            "Hospital bill"
        ],
        "required_documents": [
            "Identity proof",
            "Hospital bill",
            "Discharge summary"
        ]
    }
}


@mcp.tool()
def get_claim(claim_id: str) -> dict:
    """Retrieve an insurance claim using its claim ID."""

    claim = CLAIMS.get(claim_id)

    if not claim:
        return {"error": "Claim not found"}

    return claim


if __name__ == "__main__":
    mcp.run(transport="stdio")


#Ask: Review claim CLM-1001