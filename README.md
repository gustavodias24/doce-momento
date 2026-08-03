# Doce Momento by Mayumi — site em Flask

Site institucional responsivo para a Doce Momento by Mayumi, com catálogo visual, botões para WhatsApp, localização, redes sociais, SEO local e cabeçalhos de segurança.

## Rodar no Windows

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py app.py
```

Acesse `http://127.0.0.1:5000`.

## Rodar no Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Produção

```bash
gunicorn --bind 0.0.0.0:8000 wsgi:app
```

Mantenha HTTPS ativo na hospedagem para que a conexão SSL e os cabeçalhos de segurança funcionem corretamente. As imagens de produtos geradas por IA são identificadas no próprio site como ilustrativas.
