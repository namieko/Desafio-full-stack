# Usar uma imagem oficial do Python
FROM python:3.13-slim

# Definir diretório de trabalho dentro do container
WORKDIR /app

# Copiar o requirements.txt e instalar dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar o código da aplicação
COPY . .

# Informar qual porta o container vai expor
EXPOSE 5000

# Rodar a aplicação
CMD ["python", "app.py"]
