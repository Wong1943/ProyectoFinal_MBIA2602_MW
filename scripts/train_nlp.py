from pathlib import Path
import json, joblib, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score,precision_recall_fscore_support,classification_report,confusion_matrix
ROOT=Path(__file__).resolve().parents[1]; df=pd.read_csv(ROOT/'data/nlp/intenciones.csv')
Xtr,Xte,ytr,yte=train_test_split(df.texto,df.intencion,test_size=.25,random_state=42,stratify=df.intencion)
p=Pipeline([('tfidf',TfidfVectorizer(lowercase=True,ngram_range=(1,2),strip_accents='unicode')),('model',MultinomialNB(alpha=.25))]); p.fit(Xtr,ytr); pred=p.predict(Xte)
pr,re,f1,_=precision_recall_fscore_support(yte,pred,average='weighted',zero_division=0); m={'dataset_total':len(df),'train':len(Xtr),'test':len(Xte),'accuracy':round(accuracy_score(yte,pred),4),'precision_weighted':round(pr,4),'recall_weighted':round(re,4),'f1_weighted':round(f1,4)}
joblib.dump(p,ROOT/'app/models/nlp_model.joblib'); (ROOT/'metricas/nlp_metrics.json').write_text(json.dumps(m,indent=2),encoding='utf-8'); (ROOT/'metricas/nlp_report.txt').write_text(classification_report(yte,pred,zero_division=0),encoding='utf-8'); pd.DataFrame(confusion_matrix(yte,pred,labels=p.classes_),index=p.classes_,columns=p.classes_).to_csv(ROOT/'metricas/nlp_confusion_matrix.csv'); print(json.dumps(m,indent=2))
