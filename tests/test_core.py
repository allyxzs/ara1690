
import json,os,re,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from ara1690_pkg.core import analyze,DEMO,grafico_svg
from ara1690_pkg.web import PAGE
class T(unittest.TestCase):
    def test_demo(self):
        r=analyze(DEMO);self.assertGreater(r["count"],0);self.assertTrue(0<=r["score"]<=100);self.assertEqual(len(r["metrics"]),5)
    def test_invalid(self):
        with self.assertRaises(Exception): analyze({})
    def test_trilingual_parity(self):
        m=re.search(r"const I18N=(\{.*\});\n",PAGE);self.assertIsNotNone(m)
        d=json.loads(m.group(1));k=sorted(d["en"])
        self.assertEqual(sorted(d["pt"]),k);self.assertEqual(sorted(d["es"]),k)
        self.assertIn("localStorage",PAGE);self.assertIn('data-lang="pt"',PAGE);self.assertIn('data-lang="es"',PAGE)
    def test_readmes(self):
        root=os.path.join(os.path.dirname(__file__),"..")
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t=open(os.path.join(root,f)).read()
            self.assertIn("README.pt-BR.md",t);self.assertIn("README.es.md",t);self.assertIn("assets/demo.gif",t)
    def test_grafico_deterministic(self): self.assertEqual(grafico_svg(),grafico_svg())
if __name__=="__main__": unittest.main()
