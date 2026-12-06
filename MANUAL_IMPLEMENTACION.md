# Manual de implementacion - MBIA2602

## 1. Requisitos
- Windows 10/11 de 64 bits.
- Python 3.11 recomendado.
- PyCharm 2026.2.1.
- Git y cuenta GitHub.
- Cuenta Streamlit Community Cloud.
- cloudflared.

## 2. Abrir en PyCharm
1. Descomprime el ZIP en una ruta sin acentos, por ejemplo `C:\IA\ProyectoFinal_MBIA2602_MWO` `C:\Users\myrri\OneDrive - Universidad Tecmilenio\Bimestre 2\ProyectoFinal_MBIA2602_MWO.`
2. En PyCharm selecciona **Open** y elige esa carpeta.
3. Ve a **File > Settings > Project > Python Interpreter > Add Interpreter > Add Local Interpreter**.
4. Elige **Virtualenv**, base Python 3.11 y ubicación `.venv`.
5. Abre Terminal de PyCharm y ejecuta `python -m pip install --upgrade pip` y `pip install -r requirements.txt`.

## 3. Construir modelos y métricas reales
Desde la raíz:
```bash
python scripts/train_nlp.py
python scripts/train_vision.py
pytest -q
```
Se generan modelos en `app/models` y métricas en `metricas`. No edites las métricas manualmente.

## 4. Ejecutar local
Terminal 1:
```bash
python app/api/api.py
```
Comprueba `http://localhost:5000`.

Terminal 2:
```bash
streamlit run app/web/streamlit_app.py
```
Abre `http://localhost:8501`.

## 5. GitHub
```bash
git init
git add .
git commit -m "ProyectoFinal_MBIA2602_MWO."
git branch -M main
git remote add origin https://github.com/TU_USUARIO/TU_REPOSITORIO.git
git push -u origin main
```
No subas `.venv` ni `.streamlit/secrets.toml`.

## 6. Publicar Flask con Cloudflare Tunnel
Mantén Flask activo. En otra terminal:
```bash
cloudflared tunnel --url http://localhost:5000
```
Copia la URL `https://...trycloudflare.com`. Esta URL temporal cambia al reiniciar el túnel.

## 7. Streamlit Community Cloud
1. Selecciona **Implementa una aplicación pública desde GitHub**.
2. Repositorio: `TU_USUARIO/TU_REPOSITORIO`.
3. Rama: `main`.
4. Archivo principal: `app/web/streamlit_app.py`.
5. En **Advanced settings > Secrets** agrega:
```toml
API_BASE_URL = "https://TU-TUNEL.trycloudflare.com"
```
6. Implementa y comprueba Chatbot y Clasificador. Si reinicias cloudflared, actualiza el secreto.

## 8. Evidencias obligatorias
Captura: PyCharm con proyecto, entrenamiento NLP, entrenamiento visual, pytest aprobado, Flask `/`, `/chat`, `/predict`, Streamlit local, túnel Cloudflare, repositorio GitHub, configuración Streamlit Cloud, URL pública y logs. Usa la lista en `evidencias/CHECKLIST_EVIDENCIAS.md`.

## 9. ResNet50 opcional
El baseline incluido es ligero y reproducible. Para continuar exactamente con ResNet50:
```bash
pip install -r requirements-resnet.txt
python scripts/train_resnet50.py
```
TensorFlow puede requerir más memoria y tiempo. Registra por separado sus métricas antes de afirmar resultados.

## 10. Solución de errores
- `ModuleNotFoundError`: ejecuta desde la raíz y revisa el intérprete de PyCharm.
- `Falta el modelo`: ejecuta ambos scripts de entrenamiento.
- API no disponible: inicia Flask y valida puerto 5000.
- Error 404 en Streamlit Cloud: verifica `app/web/streamlit_app.py`.
- Cloudflare dejó de responder: reinicia el túnel y actualiza `API_BASE_URL`.
