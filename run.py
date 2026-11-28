# import uvicorn

# if __name__ == "__main__":
#     uvicorn.run("app.main:app", host="127.0.0.1", port=8080, reload=True)

from app.core.config import get_settings

settings = get_settings()

print(f"App Name: {settings.app_name}")
print(f"Open API key: {settings.openai_api_key}")
