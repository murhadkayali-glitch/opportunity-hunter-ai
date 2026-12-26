import agent,unittest,json
from unittest.mock import patch,MagicMock
class TestConnector(unittest.TestCase):
 def test_denied(self):
  with patch('agent.subprocess.check_output',return_value=b'{"match":"restricted"}'):
   with self.assertRaises(RuntimeError): agent.gateway()
 def test_scan(self):
  with patch('agent.subprocess.check_output',return_value=b'{"match":"connected","connector":{"gateway_base_url":"http://sprite.internal/v1/gateway/test"}}'),patch('agent.urllib.request.build_opener') as factory:
   op=factory.return_value.open
   good={'title':'Example','html_url':'https://github.com/test/demo/issues/9','updated_at':'2026-12-26'}
   op.return_value.__enter__.return_value.read.return_value=json.dumps({'items':[good,dict(good,html_url='https://example.org')]}).encode()
   self.assertEqual(len(agent.discover()['rows']),1)
   req=op.call_args.args[0]
   self.assertNotIn('Authorization',req.headers)
   self.assertIn('/test/search/issues?',req.full_url)
if __name__=='__main__':unittest.main()
