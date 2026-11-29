# Build the React/Vite frontend
FROM node:22-alpine AS frontend-build
WORKDIR /frontend
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

# Run FastAPI and serve the built frontend from one public service
FROM python:3.12-slim AS app
WORKDIR /app
COPY backend/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/app ./app
COPY --from=frontend-build /frontend/dist ./frontend_dist
ENV FRONTEND_DIST=/app/frontend_dist
# Render's free filesystem is ephemeral; demo data is reseeded on startup.
ENV DATABASE_PATH=/tmp/voice_saathi.db
EXPOSE 10000
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-10000}"]
