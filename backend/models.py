from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Text
)

from database import Base


class Transaction(Base):

    __tablename__ = "transactions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    transaction_id = Column(
        String,
        unique=True,
        index=True
    )

    sender = Column(
        String,
        index=True
    )

    receiver = Column(
        String,
        index=True
    )

    amount = Column(Float)

    timestamp = Column(DateTime)


class Account(Base):

    __tablename__ = "accounts"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    account = Column(
        String,
        unique=True,
        index=True
    )

    received = Column(Float, default=0)
    sent = Column(Float, default=0)

    transaction_count = Column(
        Integer,
        default=0
    )

    risk_score = Column(
        Integer,
        default=0
    )

    risk_level = Column(
        String,
        default="LOW"
    )

    reasons = Column(
        Text,
        default=""
    )