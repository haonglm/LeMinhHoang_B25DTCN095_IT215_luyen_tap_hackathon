from sqlalchemy import Column, Integer, String
from database import Base

class Teams(Base):
    __tablename__ = "Teams"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    country_name = Column(
        String(255),
        nullable=False
    )
    
    coach_name = Column(
        String(255),
        nullable=False
    )

    group_name = Column(
        String(255),
        nullable=False
    )

    points = Column(
        Integer,
        nullable= False
    )