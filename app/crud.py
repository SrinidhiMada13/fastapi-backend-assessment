from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models import Article

async def get_article(db: AsyncSession, article_id):
    result = await db.execute(select(Article).where(Article.id == article_id))
    return result.scalar_one_or_none()

async def create_article(db: AsyncSession, article):
    db.add(article)
    await db.commit()
    await db.refresh(article)
    return article
