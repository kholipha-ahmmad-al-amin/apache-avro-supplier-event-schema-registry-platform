from base64 import b64encode,b64decode
from flask import Flask,jsonify,request
from .registry import SupplierEventRegistry,AvroError
app=Flask(__name__);registry=SupplierEventRegistry()
def view(item):return {'schema_id':item.schema_id,'state':item.state,'schema':item.schema,'audits':item.audits}
def call(fn):
 try:return jsonify(fn())
 except AvroError as e:return jsonify({'code':e.code,'message':str(e)}),{'FORBIDDEN':403,'VALIDATION':400,'CONFLICT':409,'NOT_FOUND':404}[e.code]
@app.post('/schemas')
def register():
 body=request.get_json(force=True);return call(lambda:view(registry.register(request.headers.get('X-Role'),body.get('schema_id',''),body.get('schema'))))
@app.post('/schemas/<id>/approve')
def approve(id):return call(lambda:view(registry.approve(request.headers.get('X-Role'),id)))
@app.post('/schemas/<id>/publish')
def publish(id):return call(lambda:{'payload':b64encode(registry.publish(request.headers.get('X-Role'),id,request.get_json(force=True))).decode()})
@app.post('/schemas/<id>/consume')
def consume(id):
 body=request.get_json(force=True);return call(lambda:registry.consume(request.headers.get('X-Role'),id,b64decode(body.get('payload',''))))
if __name__=='__main__':app.run(host='0.0.0.0',port=15900)
