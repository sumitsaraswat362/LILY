"""
LILY 3D Botanical Animation Web Server (FastAPI)
Local and container fallback server. Vercel serves static assets from public/ directly.

Usage:
    python app.py       # Runs locally on http://localhost:10000
"""
import os
from pathlib import Path
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, StreamingResponse
import uvicorn

app = FastAPI(title="LILY 3D Botanical Animation")

BASE_DIR = Path(__file__).resolve().parent
PUBLIC_DIR = BASE_DIR / "public"
INDEX_PATH = PUBLIC_DIR / "index.html"
FAVICON_PATH = PUBLIC_DIR / "favicon.svg"


def resolve_video_path() -> Path:
    public_video = PUBLIC_DIR / "lily_3d_botanical_animation.mp4"
    if public_video.exists():
        return public_video
    return BASE_DIR / "lily_3d_botanical_animation.mp4"


@app.get("/", response_class=HTMLResponse)
async def index():
    if not INDEX_PATH.exists():
        raise HTTPException(status_code=404, detail="index.html not found.")
    return HTMLResponse(content=INDEX_PATH.read_text(encoding="utf-8"))


@app.get("/favicon.svg")
async def favicon():
    if not FAVICON_PATH.exists():
        raise HTTPException(status_code=404, detail="favicon.svg not found.")
    return FileResponse(FAVICON_PATH, media_type="image/svg+xml")


@app.get("/api/health")
async def health():
    video_path = resolve_video_path()
    exists = video_path.exists()
    return JSONResponse(
        {
            "status": "ok",
            "video_ready": exists,
            "size_bytes": video_path.stat().st_size if exists else 0,
        }
    )


def _stream_mp4(request: Request):
    video_path = resolve_video_path()
    if not video_path.exists():
        raise HTTPException(status_code=404, detail="Video file not found.")

    file_size = video_path.stat().st_size
    range_header = request.headers.get("range")

    if range_header:
        range_value = range_header.strip().replace("bytes=", "")
        parts = range_value.split("-")
        start = int(parts[0]) if parts[0] else 0
        end = int(parts[1]) if len(parts) > 1 and parts[1] else file_size - 1
        end = min(end, file_size - 1)
        if start > end or start < 0:
            raise HTTPException(status_code=416, detail="Requested range not satisfiable.")
        content_length = (end - start) + 1

        def iter_range():
            with open(video_path, "rb") as f:
                f.seek(start)
                bytes_left = content_length
                chunk_size = 1024 * 512
                while bytes_left > 0:
                    data = f.read(min(chunk_size, bytes_left))
                    if not data:
                        break
                    bytes_left -= len(data)
                    yield data

        headers = {
            "Content-Range": f"bytes {start}-{end}/{file_size}",
            "Accept-Ranges": "bytes",
            "Content-Length": str(content_length),
            "Content-Type": "video/mp4",
        }
        return StreamingResponse(iter_range(), status_code=206, headers=headers)

    def iter_full():
        with open(video_path, "rb") as f:
            while True:
                chunk = f.read(1024 * 512)
                if not chunk:
                    break
                yield chunk

    headers = {
        "Accept-Ranges": "bytes",
        "Content-Length": str(file_size),
    }
    return StreamingResponse(iter_full(), media_type="video/mp4", headers=headers)


@app.get("/video")
async def get_video(request: Request):
    return _stream_mp4(request)


@app.get("/lily_3d_botanical_animation.mp4")
async def get_static_video(request: Request):
    return _stream_mp4(request)


def main():
    port = int(os.environ.get("PORT", 10000))
    print(f"\nLILY Web Server running on http://localhost:{port}")
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=False, log_level="info")


if __name__ == "__main__":
    main()
