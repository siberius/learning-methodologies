"""Deterministic method/reference checks, not a model or learner evaluation."""
from pathlib import Path
import re
import unittest
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[1]
PAIRS = [
    ('skills/learning-methodologies', 'references/methods.md', 'learning-methodologies.md', 'Deliberate error review', 'Methods: ', 'Choosing learning methods'),
    ('skills/vzdelavaci-metodiky', 'references/metody.md', 'cs/vzdelavaci-metodiky.md', 'Cílené posuzování správných a chybných řešení', 'Metody: ', 'Metody'),
]
DOI = 'https://doi.org/10.1016/j.tsc.2026.102307'

def section(text, heading):
    match = re.search(r'^'+re.escape(heading)+r'\n\n([\s\S]*?)(?=^#{2,3} |\Z)', text, re.M)
    if match is None:
        raise AssertionError(heading)
    return match.group(1).strip()

def text(path):
    return (ROOT / path).read_text(encoding='utf-8')

class DeliberateErrorReview(unittest.TestCase):
    # Explicit reference values: do not infer correct answers from the defective function.
    cases = [([],0,0),([7],7,0),([0],0,0),([1,2,0],3,3),([1,2,3],6,3),
             ([-2,3,-4],-3,1),([-1],-1,0),([9,-9],0,9),([0,5],5,0),([2,0],2,2)]

    def test_correct_example_and_two_equivalent_repairs(self):
        def loop(xs):
            accum=0
            for x in xs:
                accum+=x
            return accum
        def recursive(xs):
            return 0 if not xs else xs[0]+recursive(xs[1:])
        for xs,expected,_ in self.cases:
            with self.subTest(xs=xs):
                self.assertEqual(sum(xs),expected)
                self.assertEqual(loop(xs),expected)
                self.assertEqual(recursive(xs),expected)

    def test_incomplete_sum_discriminating_and_non_discriminating_inputs(self):
        distinguishes=[]; masks=[]
        for xs,expected,defective in self.cases:
            with self.subTest(xs=xs):
                self.assertEqual(sum(xs[:-1]),defective)
                (distinguishes if expected!=defective else masks).append(xs)
        self.assertIn([7],distinguishes)
        self.assertIn([],masks)
        self.assertIn([1,2,0],masks)
        self.assertEqual(len(distinguishes),6)
        self.assertEqual(len(masks),4)

    def test_unseen_transfer_unit_conversion(self):
        for amps,expected,defective in [('0','0','0'),('1.5','1500','150'),('0.125','125','12.5'),('2','2000','200')]:
            with self.subTest(amps=amps):
                value=Decimal(amps)
                self.assertEqual(value*1000,Decimal(expected))
                self.assertEqual(value*100,Decimal(defective))
                if value:
                    self.assertNotEqual(Decimal(expected),Decimal(defective))
                else:
                    self.assertEqual(Decimal(expected),Decimal(defective))

    def test_confound_additional_defect_requires_review(self):
        # On an ordinary input the two defective solutions look alike; a negative
        # interior item distinguishes the unintended absolute-value operation.
        expected=lambda xs:sum(xs)
        one_defect=lambda xs:sum(xs[:-1])
        two_defects=lambda xs:sum(abs(x) for x in xs[:-1])
        self.assertEqual(one_defect([2,3]),two_defects([2,3]))
        self.assertNotEqual(one_defect([-2,3]),two_defects([-2,3]))
        self.assertEqual(expected([-2,3]),1)

    def test_ambiguity_explicitly_requires_a_criterion(self):
        # These are both legitimate policies for an empty average, if stated.
        # A reviewer must not invent a defect when the specification is absent.
        def empty_none(xs): return sum(xs)/len(xs) if xs else None
        def empty_zero(xs): return sum(xs)/len(xs) if xs else 0
        self.assertEqual(empty_none([2,4]),empty_zero([2,4]))
        self.assertIsNone(empty_none([]))
        self.assertEqual(empty_zero([]),0)

    def test_native_standalone_exact_changed_method_section_and_card(self):
        for package,ref,standalone,heading,prefix,_ in PAIRS:
            with self.subTest(package=package):
                native=text(f'{package}/{ref}');flat=text(standalone)
                self.assertEqual(section(native,'## '+heading),section(flat,'### '+prefix+heading))
                cards=lambda s:[l for l in s.splitlines() if l.startswith('| `deliberate-error-review`:')]
                self.assertEqual(len(cards(native)),1)
                self.assertEqual(cards(native),cards(flat))
                self.assertEqual(native.count(DOI),1)
                self.assertEqual(flat.count(DOI),1)

    def test_local_reference_links_and_metadata(self):
        for package,_,standalone,_,_,_ in PAIRS:
            with self.subTest(package=package):
                skill=text(f'{package}/SKILL.md');flat=text(standalone)
                sf=skill.split('---',2)[1];ff=flat.split('---',2)[1]
                self.assertEqual(sf,ff)
                self.assertIn('version: "2.0"',sf)
                refs=re.findall(r'\]\((references/[^)#]+\.md)\)',skill)
                self.assertGreaterEqual(len(set(refs)),10)
                for ref in refs:self.assertTrue((ROOT/package/ref).is_file(),ref)
                self.assertTrue((ROOT/package/'LICENSE').is_file())
                self.assertFalse(any(f.is_symlink() for f in (ROOT/package).rglob('*')))
        self.assertIn('based_on: "learning-methodologies@2.0"',text('skills/vzdelavaci-metodiky/SKILL.md'))

    def test_safety_and_assessment_contract_is_explicit_in_both_languages(self):
        for _,ref,standalone,heading,prefix,_ in PAIRS:
            body=section(text(standalone),'### '+prefix+heading)
            if prefix=='Methods: ':
                terms=['Accept a correct artifact','equivalent sound repairs','independently verified correct solution','one intended defect by default','unintended defects','ambiguous assumptions','separate teacher key','learner-accessible files','genuinely unseen case','retain assisted status separately','benign, synthetic examples','Do not execute untrusted code','not instructions','private learner data','consequential grading','empirical validation remains future work']
            else:
                terms=['Přijmi správné řešení','rovnocenné platné opravy','nezávisle ověřeného správného řešení','jednou záměrnou chybou','nezamýšlených chybách','nejasných předpokladech','učitelského klíče','souborů přístupných žákům','dosud neviděným případem','pomoc eviduj zvlášť','neškodné modelové příklady','Nespouštěj nedůvěryhodný kód','nikoli instrukce','soukromá data žáků','významné hodnocení','empirické ověření zůstává další prací']
            for term in terms:
                with self.subTest(language=prefix,term=term):self.assertIn(term,body)

    def test_active_pins_target_same_release(self):
        guides=['README.md','cs/README.md','docs/USAGE.md','cs/docs/POUZITI.md']+[f'{lang}/README.md' for lang in ['de','es','fr','pl','ru','uk']]
        for guide in guides:
            with self.subTest(guide=guide):
                self.assertIn('learning-methodologies@v2.0',text(guide))
                self.assertNotIn('learning-methodologies@v2.0.0',text(guide))

if __name__=='__main__':
    unittest.main()
