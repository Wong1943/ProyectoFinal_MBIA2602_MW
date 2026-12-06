from app.api.api import app
def test_health():
 r=app.test_client().get('/'); assert r.status_code==200; assert r.json['status']=='ok'
def test_chat_ok():
 r=app.test_client().post('/chat',json={'mensaje':'hola'}); assert r.status_code==200; assert 'intencion' in r.json
def test_chat_empty(): assert app.test_client().post('/chat',json={}).status_code==400
def test_predict_missing(): assert app.test_client().post('/predict').status_code==400
def test_404(): assert app.test_client().get('/no-existe').status_code==404
