from app.core.nlp_service import NLPService
from app.core.hybrid_agent import HybridAgent
def test_nlp():
 r=NLPService().predict('quiero consultar mi linea'); assert r['intencion']=='consulta_enrolamiento'; assert 0<=r['confianza']<=1
def test_agent():
 r=HybridAgent(NLPService()).process_text('como protegen mi privacidad'); assert r['intencion']=='privacidad'; assert 'respuesta' in r
