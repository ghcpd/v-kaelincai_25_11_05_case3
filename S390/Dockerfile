FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r Project_A_PreFix_UI/requirements.txt && python -m playwright install
ENV PORT=8001
CMD ["bash", "run_all.sh"]
