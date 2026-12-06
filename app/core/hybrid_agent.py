RESPUESTAS={
'saludo':'Hola. Puedo orientar sobre enrolamiento, privacidad y el modulo visual.',
'consulta_enrolamiento':'Este prototipo usa DN ficticios. El estado simulado de la linea es: pendiente de validacion.',
'privacidad':'No uses CURP, INE o DN reales. Los datos del proyecto son sinteticos y las imagenes se procesan en memoria.',
'ayuda':'Puedes preguntar por enrolamiento, privacidad, portal oficial o solicitar clasificar una imagen.',
'enlace_oficial':'Consulta exclusivamente los canales oficiales definidos por la institucion y valida que el dominio sea autentico.',
'clasificar_gato':'Carga una imagen JPG o PNG en el modulo visual para continuar.',
'consultar_resultado_visual':'Consulta el ultimo resultado visual mostrado en tu sesion de Streamlit.',
'despedida':'Gracias por utilizar el prototipo academico.'}
class HybridAgent:
    def __init__(self,nlp): self.nlp=nlp
    def process_text(self,text):
        pred=self.nlp.predict(text); intent=pred['intencion']
        return {**pred,'respuesta':RESPUESTAS.get(intent,'No encontre una respuesta.'),'componente':'nlp+agente_hibrido'}
