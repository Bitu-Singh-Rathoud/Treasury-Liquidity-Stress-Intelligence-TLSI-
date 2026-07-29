from fastapi import APIRouter, Request

router = APIRouter()


@router.get("/health")
def health() -> dict:
    return {"status": "ok"}


@router.get("/metrics")
def metrics(request: Request) -> dict:
    counters = getattr(request.app.state, "request_counters", {})
    return {"requests": counters}
