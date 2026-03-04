from fastapi import APIRouter, Depends, Request, status
from app.models import models
from app.db.database import SessionDep
from app.repositories.url_repo import Url


router = APIRouter(prefix= "/api/v1", tags= ["Url"])


@router.get("/url/{short_code}", response_model= models.UrlOut)
def get_url(short_code: str, db: SessionDep, request: Request, url: Url = Depends()):
    get_url = url.get_url(short_url= short_code)

    return get_url


@router.get("/url/{short_code}/stats", response_model= models.StatsOut)
def get_stats(short_code: str, db: SessionDep, url: Url = Depends()):
    get_stats = url.get_url_stats(short_code=short_code)

    return get_stats


@router.post("/url", response_model= models.UrlOut)
def create_url(base_url: models.UrlBase, request: Request, db: SessionDep, url: Url = Depends()):
    create_url = url.create_url(base_url= base_url, request= request)
    domain = str(request.base_url)
    create_url.shortCode = f"{domain}{create_url.shortCode}"

    return create_url


@router.patch("/url/{url_id}/update", response_model= models.UrlOut)
def update_url(base_url: models.UrlBase, url_id: int, db: SessionDep, url: Url = Depends()):
    update_url = url.update_url(url_id= url_id, base_url= base_url)

    return update_url


@router.delete("/url/{url_id}/delete", status_code= status.HTTP_202_ACCEPTED)
def delete_url(url_id: int, db: SessionDep, url: Url = Depends()):
    delete_url = url.delete_url(url_id= url_id)

    return delete_url