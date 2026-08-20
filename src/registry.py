from dataclasses import dataclass,field
from datetime import UTC,datetime
from io import BytesIO
from fastavro import parse_schema,schemaless_writer,schemaless_reader
class AvroError(Exception):
 def __init__(self,code,message):super().__init__(message);self.code=code
@dataclass
class SchemaRelease: schema_id:str; schema:dict; parsed:dict; state:str='draft'; audits:list[dict]=field(default_factory=list)
class SupplierEventRegistry:
 def __init__(self):self.schemas={};self.processed=set()
 def _audit(self,item,action,role):item.audits.append({'action':action,'role':role,'at':datetime.now(UTC).isoformat()})
 def register(self,role,schema_id,schema):
  if role!='schema-governor':raise AvroError('FORBIDDEN','schema-governor role is required')
  if not schema_id.startswith('AVR-') or schema_id in self.schemas:raise AvroError('CONFLICT' if schema_id in self.schemas else 'VALIDATION','schema identifier is invalid or already exists')
  try:parsed=parse_schema(schema)
  except Exception as error:raise AvroError('VALIDATION',str(error))
  required={'event_id','supplier_id','event_kind'}
  if schema.get('type')!='record' or not required.issubset({field.get('name') for field in schema.get('fields',[])}):raise AvroError('VALIDATION','schema must define supplier event identity fields')
  item=SchemaRelease(schema_id,schema,parsed);self.schemas[schema_id]=item;self._audit(item,'schema.registered',role);return item
 def approve(self,role,schema_id):
  if role!='data-architecture-chair':raise AvroError('FORBIDDEN','data-architecture-chair role is required')
  item=self._get(schema_id)
  if item.state!='draft':raise AvroError('CONFLICT','only draft schema can be approved')
  item.state='approved';self._audit(item,'schema.approved',role);return item
 def publish(self,role,schema_id,event):
  if role!='supplier-integration':raise AvroError('FORBIDDEN','supplier-integration role is required')
  item=self._get(schema_id)
  if item.state!='approved':raise AvroError('CONFLICT','only approved schema can publish events')
  try:buffer=BytesIO();schemaless_writer(buffer,item.parsed,event);payload=buffer.getvalue()
  except Exception as error:raise AvroError('VALIDATION',str(error))
  self._audit(item,'event.published',role);return payload
 def consume(self,role,schema_id,payload):
  if role!='quality-event-processor':raise AvroError('FORBIDDEN','quality-event-processor role is required')
  item=self._get(schema_id)
  if item.state!='approved':raise AvroError('CONFLICT','only approved schema can consume events')
  try:event=schemaless_reader(BytesIO(payload),item.parsed)
  except Exception as error:raise AvroError('VALIDATION',str(error))
  if event['event_id'] in self.processed:raise AvroError('CONFLICT','event already processed')
  self.processed.add(event['event_id']);self._audit(item,'event.consumed',role);return event
 def _get(self,id):
  item=self.schemas.get(id)
  if not item:raise AvroError('NOT_FOUND','schema release was not found')
  return item
