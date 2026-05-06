import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from parser import ConfigParser

def test_parse_row_simple():
    row = ['1', 'BANCO EMISOR', '1', '05', '05', '9(05)', 'R']
    parsed = ConfigParser.parse_row(row)
    assert parsed is not None
    assert parsed['name'] == 'BANCO EMISOR'
    assert parsed['position'] == [0, 5]

def test_parse_row_with_dash():
    row = ['10', 'NUMERO DE LIQUIDACION', '49', '-', '50', '02', '9(02)', 'R']
    parsed = ConfigParser.parse_row(row)
    assert parsed is not None
    assert parsed['name'] == 'NUMERO DE LIQUIDACION'
    assert parsed['position'] == [48, 50]

def test_parse_row_multi_part_name():
    row = ['13', 'IMPORTE ORIGEN', 'CLAVE DE MONEDA DEL', '77', '79', '03', '9(3)', 'R']
    parsed = ConfigParser.parse_row(row)
    assert parsed is not None
    assert parsed['name'] == 'IMPORTE ORIGEN CLAVE DE MONEDA DEL'
    assert parsed['position'] == [76, 79]

def test_infer_type_money():
    assert ConfigParser.infer_type('IMPORTE TOTAL', ['...']) == 'money'
    assert ConfigParser.infer_type('CUOTA', ['IVA DE LA CUOTA']) == 'money'

def test_infer_type_date():
    assert ConfigParser.infer_type('FECHA DE CONSUMO', ['...']) == 'date'
    assert ConfigParser.infer_type('PROCESO', ['RRMMDD']) == 'date'

if __name__ == "__main__":
    test_parse_row_simple()
    test_parse_row_with_dash()
    test_parse_row_multi_part_name()
    test_infer_type_money()
    test_infer_type_date()
    print("All tests passed!")
