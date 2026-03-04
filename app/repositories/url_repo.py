from fastapi import HTTPException, status
from sqlmodel import select
from app.db.database import SessionDep
from app.services.url_services import shorten_url
from app.models import models
from app.utils import helpers


class Url:

    def __init__(self, db: SessionDep):
        self.db = db


    def create_url(self, base_url: models.UrlBase, request):
        add_url = models.Url(**base_url.model_dump())

        self.db.add(add_url)
        self.db.commit()
        self.db.refresh(add_url)

        base_domains = str(request.base_url)
        get_shorten_url = shorten_url(url_id= add_url.id, base_domain= base_domains)

        add_url.shortCode = get_shorten_url

        self.db.add(add_url)
        self.db.commit()
        self.db.refresh(add_url)

        return add_url


    def get_url(self, short_url: str):
        query = select(models.Url).where(models.Url.shortCode == short_url)
        get_url = self.db.exec(query).first()

        if not get_url:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Invalid URL")

        return get_url
    
    
    def get_url_stats(self, short_code: str):
        query = select(models.Url).where(models.Url.shortCode == short_code)
        get_stats = self.db.exec(query).first()

        if not get_stats:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "URL's ID not found!")

        return get_stats
    

    def save_log(self, url_id: int, ip_address: str, user_agent: str):
        query = self.db.get(models.Url, url_id)

        if not query:
            print("Can't find URL's ID")
            return
        
        add_stat = models.Stats(ip_address= ip_address, user_agent= user_agent, url_id= url_id)

        self.db.add(add_stat)

        current_count = query.accessCount or 0
        query.accessCount = current_count + 1

        self.db.add(query)
        self.db.commit()


    def delete_url(self, url_id: int):
        query = self.db.get(models.Url, url_id)

        if not query:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "URL's ID not found!")

        self.db.delete(query)
        self.db.commit()
        
        return {"msg": "Url deleted successfully"}
    

    def update_url(self, url_id: int, base_url: models.UrlBase):
        query = self.db.get(models.Url, url_id)

        if not query:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "URL's ID not found!")

        url = base_url.model_dump(exclude_unset= True)

        query.sqlmodel_update(url)

        self.db.add(query)
        self.db.commit()
        self.db.refresh(query)

        return query