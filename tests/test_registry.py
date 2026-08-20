import unittest
from src.registry import SupplierEventRegistry,AvroError
def schema():return {'type':'record','name':'SupplierEvent','fields':[{'name':'event_id','type':'string'},{'name':'supplier_id','type':'string'},{'name':'event_kind','type':'string'},{'name':'severity','type':'int'}]}
def event():return {'event_id':'EVT-266','supplier_id':'SUP-266','event_kind':'quality.incident','severity':4}
class AvroRegistryTests(unittest.TestCase):
 def test_register_approve_publish_and_consume_binary_event(self):
  app=SupplierEventRegistry();app.register('schema-governor','AVR-266',schema());app.approve('data-architecture-chair','AVR-266');payload=app.publish('supplier-integration','AVR-266',event());self.assertEqual(app.consume('quality-event-processor','AVR-266',payload)['event_id'],'EVT-266')
 def test_validation_authorization_conflict_and_missing_controls(self):
  app=SupplierEventRegistry()
  with self.assertRaises(AvroError):app.register('supplier-integration','AVR-266',schema())
  with self.assertRaises(AvroError):app.register('schema-governor','bad',{'type':'record','name':'Bad','fields':[]})
  app.register('schema-governor','AVR-266',schema())
  with self.assertRaises(AvroError):app.register('schema-governor','AVR-266',schema())
  with self.assertRaises(AvroError):app.publish('supplier-integration','AVR-266',event())
  with self.assertRaises(AvroError):app.approve('data-architecture-chair','AVR-none')
 def test_duplicate_event_and_invalid_payload_are_rejected(self):
  app=SupplierEventRegistry();app.register('schema-governor','AVR-266',schema());app.approve('data-architecture-chair','AVR-266');payload=app.publish('supplier-integration','AVR-266',event());app.consume('quality-event-processor','AVR-266',payload)
  with self.assertRaises(AvroError):app.consume('quality-event-processor','AVR-266',payload)
  with self.assertRaises(AvroError):app.consume('quality-event-processor','AVR-266',b'bad')

