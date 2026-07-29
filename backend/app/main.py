from collections import Counter

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from app.api.router import router
from app.core.config import get_settings
from app.core.exceptions import register_exception_handlers
from app.core.logging import configure_logging
from app.core.rate_limit import RateLimitMiddleware
from app.db.base import Base
from app.db.session import engine
from app.models import treasury  # noqa: F401

settings = get_settings()
configure_logging()

app = FastAPI(title=settings.app_name)
app.state.request_counters = Counter()


@app.middleware("http")
async def count_requests(request, call_next):
    response = await call_next(request)
    key = f"{request.method}:{request.url.path}"
    app.state.request_counters[key] += 1
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(
    RateLimitMiddleware,
    max_requests=settings.rate_limit_requests,
    window_seconds=settings.rate_limit_window_seconds,
)

register_exception_handlers(app)
app.include_router(router, prefix=settings.api_prefix)


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
