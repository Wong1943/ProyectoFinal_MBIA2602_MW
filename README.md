# Proyecto Final MBIA2602 - Enrolamiento TEMM IA
Prototipo académico que integra NLP, clasificación visual, agente híbrido, Flask y Streamlit. Todos los datos son sintéticos.

## Inicio rápido desde la raíz
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/train_nlp.py
python scripts/train_vision.py
pytest -q
```
Terminal 1: `python app/api/api.py`  
Terminal 2: `streamlit run app/web/streamlit_app.py`

Consulta `MANUAL_IMPLEMENTACION.md` para PyCharm, GitHub, Cloudflare y Streamlit Cloud.
