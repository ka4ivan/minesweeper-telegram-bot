from sqlalchemy import select, func, case

from bot.db import SessionLocal
from bot.models.db.game import Game
from bot.models.game_status import GameStatus


class PostgresRepository:

    async def save_game_result(self, game):
        async with SessionLocal() as session:
            result = Game(
                user_id=game.user_id,
                mode=game.mode,
                width=game.width,
                height=game.height,
                mines=game.mines,
                status=game.status,
                duration=game.time_spent,
            )
            session.add(result)
            await session.commit()

    async def get_statistics(self, user_id: int, mode: str | None = None):
        async with SessionLocal() as session:
            stmt = select(
                func.count(Game.id).label("total"),
                func.sum(case((Game.status == GameStatus.WON, 1), else_=0)).label("wins"),
                func.sum(case((Game.status == GameStatus.LOST, 1), else_=0)).label("loses"),
                func.min(case((Game.status == GameStatus.WON, Game.duration))).label("best_time"),
            ).where(Game.user_id == user_id)

            if mode and mode != "overall":
                stmt = stmt.where(Game.mode == mode)

            result = await session.execute(stmt)
            row = result.one()

            return {
                "total": row.total or 0,
                "wins": row.wins or 0,
                "loses": row.loses or 0,
                "best_time": row.best_time,
            }
