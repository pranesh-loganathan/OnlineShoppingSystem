FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install flask flask_sqlalchemy flask_login

EXPOSE 5000

CMD ["python", "app.py"]