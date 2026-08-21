from typing import List

from pydantic import BaseModel


class AccountResult(BaseModel):

    account: str

    risk_score: int

    risk_level: str

    reasons: List[str]


class Summary(BaseModel):

    transactions: int

    accounts: int

    suspicious_accounts: int

    suspicious_networks: int


class NetworkResult(BaseModel):

    network_id: int

    members: List[str]

    risk_score: int

    risk_level: str