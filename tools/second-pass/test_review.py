import io,json,unittest
from pypdf import PdfWriter
from review import extract_pdf, make_chunks, verify_findings, review_chunk
PAGES=[{"page":1,"text":"Participants were randomly assigned to the control group. No uncertainty intervals were reported."},{"page":2,"text":"The code and dataset are available on request."}]
FINDING={"category":"Statistics and evaluation","priority":"question","page":1,"quote":"No uncertainty intervals were reported.","observation":"Intervals may be absent here.","verification":"Check full methods, tables and supplement."}
class Tests(unittest.TestCase):
    def test_chunk_coverage(self):
        chunks=make_chunks(PAGES,23)
        for p in PAGES:
            self.assertEqual("".join(x["text"] for c in chunks for x in c if x["page"]==p["page"]),p["text"])
        self.assertTrue(all(sum(len(p["text"]) for p in c)<=23 for c in chunks))
    def test_anchors(self):
        findings=verify_findings({"findings":[FINDING,{**FINDING,"page":2},{**FINDING,"quote":"Invented quote from a different paper."}]},PAGES)
        self.assertEqual([x["anchored"] for x in findings],[True,False,False])
    def test_mock_api(self):
        def mock(payload):
            self.assertFalse(payload["store"])
            self.assertIn("[PDF PAGE 1]",payload["input"])
            self.assertEqual(payload["text"]["format"]["type"],"json_schema")
            return {"status":"completed","output":[{"content":[{"type":"output_text","text":json.dumps({"findings":[FINDING]})}]}]}
        self.assertTrue(review_chunk(PAGES,"test-key","gpt-5-mini",transport=mock)[0]["anchored"])
    def test_incomplete(self):
        with self.assertRaises(ValueError): review_chunk(PAGES,"test-key","gpt-5-mini",transport=lambda _:{"status":"incomplete"})
    def test_empty_pdf(self):
        buf=io.BytesIO(); w=PdfWriter(); w.add_blank_page(100,100);w.write(buf)
        with self.assertRaisesRegex(ValueError,"No selectable text"): extract_pdf(buf.getvalue())
    def test_non_pdf(self):
        with self.assertRaises(ValueError): extract_pdf(b"not PDF")
if __name__=="__main__": unittest.main()
