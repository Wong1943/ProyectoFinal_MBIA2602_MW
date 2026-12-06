from pathlib import Path
import sys, logging, time
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT))
from flask import Flask,request,jsonify
from werkzeug.utils import secure_filename
from app.core.nlp_service import NLPService
from app.core.vision_service import VisionService
from app.core.hybrid_agent import HybridAgent
LOG=ROOT/'app/logs/api.log'; LOG.parent.mkdir(exist_ok=True)
logging.basicConfig(filename=LOG,level=logging.INFO,format='%(asctime)s %(levelname)s %(message)s')
app=Flask(__name__); app.config['MAX_CONTENT_LENGTH']=5*1024*1024
nlp=NLPService(); vision=VisionService(); agent=HybridAgent(nlp)
@app.get('/')
def health(): return jsonify({'status':'ok','servicio':'Enrolamiento TEMM IA','endpoints':['/chat','/predict','/agent']})
@app.post('/chat')
def chat():
    t=time.perf_counter(); data=request.get_json(silent=True) or {}; msg=str(data.get('mensaje','')).strip()
    if not msg:return jsonify({'error':"Envia JSON con 'mensaje' no vacio"}),400
    out=agent.process_text(msg); out['latencia_segundos']=round(time.perf_counter()-t,4); logging.info('chat intent=%s latency=%s',out['intencion'],out['latencia_segundos']); return jsonify(out)
@app.post('/agent')
def agent_endpoint(): return chat()
@app.post('/predict')
def predict():
    t=time.perf_counter()
    if 'file' not in request.files:return jsonify({'error':"No se recibio el campo 'file'"}),400
    f=request.files['file']; name=secure_filename(f.filename or '')
    if not name or Path(name).suffix.lower() not in {'.jpg','.jpeg','.png'}: return jsonify({'error':'Formato no permitido. Usa JPG, JPEG o PNG'}),400
    try: out=vision.predict(f.read())
    except Exception: logging.exception('Imagen invalida'); return jsonify({'error':'El archivo no es una imagen valida'}),400
    out.update({'archivo':name,'latencia_segundos':round(time.perf_counter()-t,4),'componente':'vision+agente_hibrido'}); logging.info('predict class=%s latency=%s',out['clase'],out['latencia_segundos']); return jsonify(out)
@app.errorhandler(413)
def too_large(_): return jsonify({'error':'El archivo supera 5 MB'}),413
@app.errorhandler(404)
def not_found(_): return jsonify({'error':'Endpoint no encontrado'}),404
@app.errorhandler(500)
def internal(_): return jsonify({'error':'Error interno controlado'}),500
if __name__=='__main__': app.run(host='0.0.0.0',port=5000,debug=False)
