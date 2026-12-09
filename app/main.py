from fastapi import FastAPI

from app.config import Settings


def create_app() -> FastAPI:
    settings = Settings()
    app = FastAPI(title="triage-service", version=settings.build_version)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "version": settings.build_version}

    return app
