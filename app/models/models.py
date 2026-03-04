from typing import List, Optional
from sqlmodel import Relationship, SQLModel, Field
from datetime import datetime


#DATA SCHEMAS
class UrlBase(SQLModel):
    url: str | None = Field(index= True)

class UrlOut(UrlBase): #RESPONSE
    id: int
    shortCode: str
    accessCount: int
    created_at: datetime
    updated_at: datetime

class StatsBase(SQLModel):
    ip_address: int | None
    user_agent: int | None
    access_at: datetime = Field(default_factory= datetime.now)

class StatsOut(UrlOut):
    stats: List[StatsBase] = []

    class Config:
        from_attributes = True




#DATABASE MODELS
class Url(UrlBase, table= True):
    id: int = Field(primary_key= True, default= None)
    shortCode: str | None = Field(index= True, default= None)
    accessCount: int | None = Field(index= True, default= None)
    created_at: datetime = Field(default_factory= datetime.now)
    updated_at: datetime = Field(default_factory= datetime.now)

    stats: List["Stats"] = Relationship(back_populates="url")

class Stats(StatsBase, table= True):
    id: int = Field(primary_key= True, default= None)
    url_id: int = Field(foreign_key= "url.id")

    url: Optional["Url"] = Relationship(back_populates="stats")
