from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import ArticleCreate, ArticleUpdate, ArticleResponse
from app.models import Article
from app.external import fetch_article, generate_summary
from app.crud import get_article, create_article

router = APIRouter(prefix="/articles", tags=["Articles"])

# POST
@router.post("/", response_model=ArticleResponse, status_code=201)
async def create(article: ArticleCreate, db: AsyncSession = Depends(get_db)):
    data = await fetch_article(article.external_post_id)
    new_article = Article(
        title=data["title"],
        content=data["body"],
        summary=generate_summary(data["body"]),
        external_id=article.external_post_id
    )
    return await create_article(db, new_article)

# GET
@router.get("/{article_id}", response_model=ArticleResponse)
async def read(article_id, db: AsyncSession = Depends(get_db)):
    article = await get_article(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    return article

# PUT
@router.put("/{article_id}", response_model=ArticleResponse)
async def update(article_id, data: ArticleUpdate, db: AsyncSession = Depends(get_db)):
    article = await get_article(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")

    article.title = data.title
    article.content = data.content
    article.summary = generate_summary(data.content)

    await db.commit()
    await db.refresh(article)
    return article

# DELETE
@router.delete("/{article_id}", status_code=204)
async def delete(article_id, db: AsyncSession = Depends(get_db)):
    article = await get_article(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")

    await db.delete(article)
    await db.commit()
