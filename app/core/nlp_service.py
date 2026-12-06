from pathlib import Path
import joblib
ROOT=Path(__file__).resolve().parents[2]
MODEL=ROOT/'app/models/nlp_model.joblib'

class NLPService:
    def __init__(self):
        if not MODEL.exists():
            raise FileNotFoundError('Falta el modelo NLP. Ejecuta: python scripts/train_nlp.py')
        self.pipeline=joblib.load(MODEL)
    def predict(self,text):
        text=(text or '').strip()
        if not text: raise ValueError('El mensaje no puede estar vacio')
        probs=self.pipeline.predict_proba([text])[0]
        i=int(probs.argmax())
        return {'intencion':str(self.pipeline.classes_[i]),'confianza':round(float(probs[i]),4)}
