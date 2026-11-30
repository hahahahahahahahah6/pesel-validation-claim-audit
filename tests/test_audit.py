import datetime
import json
import tempfile
import unittest
from pathlib import Path
from pesel_validation_claim_audit.audit import audit, claims, evidence, main, prose
from pesel_validation_claim_audit.phrases import PESELVALIDATION, NOPESELVALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_lists(self):
        self.assertEqual([len(set(x)) for x in (PESELVALIDATION, NOPESELVALIDATION, GENERIC_NAMES)], [50, 24, 24])
        for name in GENERIC_NAMES:
            self.assertIn(name.replace('_', ' '), PESELVALIDATION)
        for phrase in NOPESELVALIDATION:
            self.assertTrue(any(x in phrase for x in PESELVALIDATION))
        self.assertEqual(len(README_PROSE_BAN), 74)

    def test_claims(self):
        for value in PESELVALIDATION:
            with self.subTest(value=value): self.assertEqual(claims(value), (True, False))
        for value in NOPESELVALIDATION:
            with self.subTest(value=value): self.assertEqual(claims(value), (False, True))
        self.assertEqual(claims(prose('```\nvalidate pesel\n```')), (False, False))
        self.assertEqual(claims(prose('`validate pesel`')), (True, False))
        self.assertEqual(claims('documented pesel validation claim false'), (True, False))
        self.assertEqual(claims('pesel validation claim audit'), (True, False))
        self.assertEqual(claims('documented no pesel validation claim false'), (False, True))

    def test_stdnum(self):
        routes = ['import stdnum.pl.pesel\nstdnum.pl.pesel.validate(x)', 'import stdnum.pl.pesel as pe\npe.is_valid(x)', 'from stdnum.pl import pesel\npesel.validate(x)', 'from stdnum.pl.pesel import validate as v\nv(x)', 'from stdnum import pl\npl.pesel.is_valid(x)', 'import stdnum\nstdnum.pl.pesel.validate(x)']
        for route in routes:
            with self.subTest(route=route): self.assertTrue(evidence(route))
        for route in ['validate(x)', 'x.validate(x)', 'from stdnum.pl.pesel import validate\ndef validate(x): pass\nvalidate(x)']:
            with self.subTest(route=route): self.assertFalse(evidence(route))
        try:
            from stdnum.pl import pesel
            from stdnum.exceptions import InvalidFormat, InvalidLength, InvalidChecksum, InvalidComponent
        except ImportError:
            return
        for value in ['44051401359','00210112344','02270812343','02122401358','02211307589','22222222222']:
            self.assertIs(pesel.is_valid(value), True)
        for value in ['44051401358','00210112349','02270812340','4405140135','440514013590','00000000000','11111111111','44131401350','',None,44051401359,b'44051401359']:
            self.assertIs(pesel.is_valid(value), False)
        for value in ['44051401359','440514 01359','440-514-01359',' 44051401359','44051401359 ','44051401359\n']:
            self.assertEqual(pesel.validate(value), '44051401359')
        for kind, values in [(InvalidFormat,['440.514.01359','','4405140135a','44051401359x',{'a':1},['44051401359','X']]),(InvalidLength,['4405140135','440514013590']),(InvalidChecksum,['44051401358','44130101359']),(InvalidComponent,['00000000000','44131401350','45022901357'])]:
            for value in values:
                with self.assertRaises(kind): pesel.validate(value)
        for value, expected in [('4405140135','9'),('0021011234','4'),('0227081234','3'),('44','4'),('','0')]: self.assertEqual(pesel.calc_check_digit(value), expected)
        with self.assertRaises(ValueError): pesel.calc_check_digit('440514013a')
        self.assertFalse(hasattr(pesel, 'format'))
        self.assertFalse(hasattr(pesel, '_calc_check_digit'))
        self.assertEqual(pesel.compact('440 514 01359'), '44051401359')
        self.assertEqual(pesel.compact('440.514.01359'), '440.514.01359')
        for value, expected in [('44051401359',datetime.date(1944,5,14)),('00210112344',datetime.date(2000,1,1)),('44051401358',datetime.date(1944,5,14))]: self.assertEqual(pesel.get_birth_date(value), expected)
        self.assertEqual(pesel.get_gender('44051401359'), 'M')
        self.assertEqual(pesel.get_gender('00210112344'), 'F')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('x.' + name + '(x)'))
                self.assertTrue(evidence('from lib import ' + name + ' as v\nv(x)'))
                self.assertFalse(evidence(name + '(x)'))
        for module, name in [('validators','pesel'),('idutils','is_pesel')]:
            try: lib = __import__(module)
            except ImportError: continue
            self.assertFalse(hasattr(lib, name))

    def test_not_evidence(self):
        for name in ['compact','clean','calc_check_digit','get_birth_date','get_gender','format']:
            self.assertFalse(evidence('from stdnum.pl import pesel\npesel.' + name + '(x)'))
        for source in ['"validate pesel"', '# validate pesel', 'from stdnum.pl.pesel import validate', 'import subprocess\nsubprocess.run(["validate pesel"])', 'def broken(:', 'len(x)==11', 'x.isdigit()', 'obj.lookup_pesel(x)', 'obj.generate_pesel()', "is_pmid('44051401359')", "is_gnd('11111111111')", "is_handle('44051401359')"]:
            self.assertFalse(evidence(source))
        for module in ['stdnum.luhn', 'stdnum.pl.nip', 'stdnum.pl.regon', 'stdnum.br.cpf', 'stdnum.br.cnpj', 'stdnum.isin', 'validators', 'idutils', 're', 'stdnum.fr.siren', 'stdnum.nl.bsn', 'stdnum.es.dni', 'stdnum.isni']:
            for name in ['validate', 'is_valid', 'checksum', 'calc_check_digit', '_calc_check_digits', 'isin', 'is_pmid', 'is_gnd', 'is_handle', 'is_rfc3987_iri', 'is_email', 'is_url', 'is_urn', 'is_lsid', 'match']:
                with self.subTest(module=module, name=name): self.assertFalse(evidence('import ' + module + ' as m\nm.' + name + '(x)'))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); (p / 'README.md').write_text('validate pesel'); (p / 'a.py').write_text('from stdnum.pl import pesel'); (p / 'b.py').write_text('pesel.validate(x)'); self.assertFalse(audit(p)['production_evidence'])

    def test_cli(self):
        from contextlib import redirect_stdout, redirect_stderr
        from io import StringIO
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'docs').mkdir(); (root/'docs'/'x.md').write_text('validate pesel')
            with redirect_stdout(StringIO()):
                self.assertEqual(main(['audit',d]),2)
                self.assertEqual(main(['audit',d,'--ignore','docs','--ignore','other']),0)
                self.assertEqual(main(['audit',d,'--json']),2)
            (root/'tests').mkdir(); (root/'tests'/'test_a.py').write_text('obj.validate_pesel(x)')
            with redirect_stdout(StringIO()):
                self.assertEqual(main(['audit',d]),0)
                self.assertEqual(main(['audit',d,'--fail-on','medium']),2)
            with redirect_stderr(StringIO()): self.assertEqual(main(['audit',d+'/missing']),1)
        with redirect_stdout(StringIO()) as out:
            with self.assertRaises(SystemExit) as ex: main(['--version'])
            self.assertEqual(ex.exception.code,0)
            self.assertEqual(out.getvalue().strip(),'0.1.0')
        root=Path(__file__).resolve().parents[1]
        self.assertFalse(audit(root)['findings'])
        readme=(root/'README.md').read_text(); outside=prose(readme)
        self.assertEqual(claims(outside),(False,False))
        for name in ['pesel-validation-claim-audit','documented-pesel-validation-claim-false','documented-no-pesel-validation-claim-false']: self.assertNotIn(name, outside)
        self.assertNotIn('the phrase',readme.lower()); self.assertNotIn('a tool that',readme.lower())
