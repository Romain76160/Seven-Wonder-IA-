FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=bind,source=.,target=/src if ls /src/wheels/*.whl >/dev/null 2>&1; then export PIP_NO_INDEX=1 PIP_FIND_LINKS=/src/wheels; fi; pip install --no-cache-dir -r requirements.txt
COPY --chmod=644 app.py rooms.py engine.js Seven-Wonders.html ./
RUN mkdir /data && chown 10001 /data
ENV GAME_DATA=/data
USER 10001
EXPOSE 8080
CMD ["gunicorn","--workers=1","--preload","--bind=0.0.0.0:8080","app:app"]
