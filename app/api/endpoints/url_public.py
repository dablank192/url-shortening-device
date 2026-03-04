from fastapi import APIRouter, BackgroundTasks, Depends, Request
from fastapi.responses import RedirectResponse
from app.db.database import SessionDep
from app.repositories.url_repo import Url
from app.utils import helpers


router = APIRouter(prefix= "/redirect", tags= ["Public"])

@router.get("/{short_code}")
def find_and_redirect(short_code: str, db: SessionDep, request: Request, background_tasks: BackgroundTasks, url: Url = Depends()):
    url_record = url.get_url(short_url= short_code)

    stat = helpers.get_headers(request= request)

    background_tasks.add_task(url.save_log, url_id= url_record.id, ip_address = stat["ip_address"], user_agent = stat["user_agent"])

    return RedirectResponse(url= url_record.url, status_code= 307)