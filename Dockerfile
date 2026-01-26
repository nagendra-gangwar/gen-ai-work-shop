FROM python:3.11-slim

WORKDIR /workspace

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY faq_qa_system.py .
COPY faqs/ ./faqs/

ENTRYPOINT ["python3", "faq_qa_system.py"]
