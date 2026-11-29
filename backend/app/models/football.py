from app.models.base import Base
from datetime import date, datetime
from sqlalchemy import Date, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base

class Competition(Base):
	__tablename__ = "competitions"
	
	id: Mapped[int] = mapped_column(primary_key=True)
	name: Mapped[str] = mapped_column(String(100))
	code: Mapped[str] = mapped_column(
		String(20), unique=True, index=True
		)
	country: Mapped[str | None] = mapped_column(
		String(80), nullable=True
	)
	
class Season(Base):
	__tablename__ = "seasons"
	
	id: Mapped[int] = mapped_column(primary_key=True)
	competition_id: Mapped[int] = mapped_column(
		ForeignKey("competitions.id")
	)
	name: Mapped[str] = mapped_column(String(20))
	start_date: Mapped[date | None] = mapped_column(
		Date, nullable=True
	)
	end_date: Mapped[date | None] = mapped_column(
		Date, nullable=True
	)
	
class Team(Base):
	__tablename__ = "teams"
	
	id: Mapped[int] = mapped_column(primary_key=True)
	name: Mapped[str] = mapped_column(String(100))
	short_name: Mapped[str | None] = mapped_column(
		String(20), nullable=True
	)
	country: Mapped[str | None] = mapped_column(
		String(80), nullable=True
	)
	
class Match(Base):
	__tablename__ = "matches"
	
	id: Mapped[int] = mapped_column(primary_key=True)
	season_id: Mapped[int] = mapped_column(
		ForeignKey("seasons.id")
	)
	home_team_id: Mapped[int] = mapped_column(
		ForeignKey("teams.id")
	)
	away_team_id: Mapped[int] = mapped_column(
		ForeignKey("teams.id")
	)
	kickoff: Mapped[datetime | None] = mapped_column(
		DateTime(timezone=True), nullable=True
	)
	status: Mapped[str] = mapped_column(
		String(20), default="scheduled"
	)
	home_score: Mapped[int | None] = mapped_column(
		nullable=True
	)
	away_score: Mapped[int | None] = mapped_column(
		nullable=True
	)
