from pathlib import Path
import io, joblib, numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
MODEL=ROOT/'app/models/vision_model.joblib'

def features(data):
    im=Image.open(io.BytesIO(data)).convert('RGB').resize((64,64))
    a=np.asarray(im,dtype=np.float32)/255.0
    mean=a.mean((0,1)); std=a.std((0,1));
    q=np.quantile(a,[.1,.5,.9],axis=(0,1)).reshape(-1)
    return np.r_[mean,std,q]
class VisionService:
    def __init__(self):
        if not MODEL.exists(): raise FileNotFoundError('Falta modelo visual. Ejecuta: python scripts/train_vision.py')
        self.model=joblib.load(MODEL)
    def predict(self,data):
        p=self.model.predict_proba([features(data)])[0]; i=int(p.argmax())
        return {'clase':str(self.model.classes_[i]),'confianza':round(float(p[i]),4),'probabilidades':{str(c):round(float(v),4) for c,v in zip(self.model.classes_,p)}}
