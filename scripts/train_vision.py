from pathlib import Path
import json,joblib,numpy as np
from PIL import Image
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,precision_recall_fscore_support,classification_report,confusion_matrix
ROOT=Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0,str(ROOT))
import sys
sys.path.insert(0,str(ROOT))
from app.core.vision_service import features
def load(split):
 X=[]; y=[]
 for clsdir in sorted((ROOT/'data/vision'/split).iterdir()):
  for p in clsdir.glob('*.png'): X.append(features(p.read_bytes())); y.append(clsdir.name)
 return np.array(X),np.array(y)
Xtr,ytr=load('train'); Xte,yte=load('test'); model=RandomForestClassifier(n_estimators=200,random_state=42,class_weight='balanced'); model.fit(Xtr,ytr); pred=model.predict(Xte); pr,re,f1,_=precision_recall_fscore_support(yte,pred,average='weighted',zero_division=0); m={'dataset_total':len(ytr)+len(yte),'train':len(ytr),'test':len(yte),'accuracy':round(accuracy_score(yte,pred),4),'precision_weighted':round(pr,4),'recall_weighted':round(re,4),'f1_weighted':round(f1,4),'modelo':'RandomForest sobre caracteristicas RGB; baseline reproducible'}
joblib.dump(model,ROOT/'app/models/vision_model.joblib'); (ROOT/'metricas/vision_metrics.json').write_text(json.dumps(m,indent=2),encoding='utf-8'); (ROOT/'metricas/vision_report.txt').write_text(classification_report(yte,pred,zero_division=0),encoding='utf-8'); pd=__import__('pandas'); pd.DataFrame(confusion_matrix(yte,pred,labels=model.classes_),index=model.classes_,columns=model.classes_).to_csv(ROOT/'metricas/vision_confusion_matrix.csv'); print(json.dumps(m,indent=2))
