import unittest,json
from analizar import ROOT,rut_candidate

class TestAnalysis(unittest.TestCase):
    def test_identifier_scope(self):
        self.assertEqual(rut_candidate('R/000000000123'),'000000000123')
        self.assertIsNone(rut_candidate('C/12345678'))
        self.assertIsNone(rut_candidate('R/123'))
    def test_real_reconciliation(self):
        x=json.loads((ROOT/'resultados.json').read_text(encoding='utf-8'));a=x['arce'];r=x['rupe']
        self.assertEqual(sum(r['statuses'].values()),r['records'])
        self.assertEqual(sum(a['packages'].values()),a['releases']); self.assertEqual(sum(a['monthly_package_counts'].values()),a['releases'])
        self.assertEqual(a['candidate_matches_rupe_nov2026']+a['candidate_not_matched_rupe_nov2026'],a['distinct_r_prefix_12_digit_ids'])
        self.assertLessEqual(a['ocids_in_both'],min(a['ocids_with_tender_data'],a['ocids_with_award_data']))
    def test_no_row_identifiers_exported(self):
        x=(ROOT/'resultados.json').read_text(encoding='utf-8');self.assertNotIn('R/',x);self.assertNotIn('domicilio_fiscal',x)

if __name__=='__main__':unittest.main()
