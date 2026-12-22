# PNTTWIKI: ảnh chạy web (FastAPI + Jinja2), DB gắn chỉ đọc ở /data/pntt.db.
# --no-access-log: log uvicorn có IP thô; guard tự ghi log JSON với IP băm (K3 đợt 2).
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PNTT_DB=/data/pntt.db
WORKDIR /app
COPY web/requirements.txt web/requirements.txt
RUN pip install --no-cache-dir -r web/requirements.txt
COPY web web
USER nobody
EXPOSE 8000
CMD ["uvicorn", "web.app:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1", "--proxy-headers", "--forwarded-allow-ips", "*", "--no-access-log"]
