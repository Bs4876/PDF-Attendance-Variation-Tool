from app.logic.validator import ValidatingGeneratorDecorator
from app.interfaces.generator_interface import BaseResponseGenerator


class _GoodGenerator(BaseResponseGenerator):
    def calculate_variation(self, data):
        # returns a report with one good row
        class Row:
            start_time = "08:00"
            end_time = "17:00"

        data.rows = [Row()]
        return data


class _BadGenerator(BaseResponseGenerator):
    def calculate_variation(self, data):
        class Row:
            start_time = "18:00"
            end_time = "08:00"

        data.rows = [Row()]
        return data


def test_validator_allows_good():
    gen = ValidatingGeneratorDecorator(_GoodGenerator())
    class R: pass
    r = R()
    r.rows = []
    out = gen.calculate_variation(r)
    assert len(out.rows) == 1


def test_validator_rejects_bad():
    gen = ValidatingGeneratorDecorator(_BadGenerator())
    class R: pass
    r = R()
    r.rows = []
    try:
        gen.calculate_variation(r)
        assert False, "Expected ValueError"
    except ValueError:
        pass
