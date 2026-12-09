
from typing import Literal, Optional
from pydantic import BaseModel, Field


class Finding(BaseModel):

    agent: str

    category: Literal[
        "code_review",
        "security",
        "architecture",
        "static_analysis"
    ]

    severity: Literal[
        "critical",
        "high",
        "medium",
        "low",
        "info"
    ]

    status: Literal[
        "confirmed",
        "potential",
        "recommendation"
    ]

    file: str

    line: Optional[int] = None

    problem: str

    evidence: str

    explanation: str

    suggested_fix: str

    confidence: float = Field(ge=0.0, le=1.0)


class AgentResult(BaseModel):

    agent_name: str

    status: Literal["success", "partial", "failed"]

    findings: list[Finding] = Field(default_factory=list)

    error: Optional[str] = None
