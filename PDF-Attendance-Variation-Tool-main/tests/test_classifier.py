from app.classifier import classify_text


def test_classify_type_a():
    text = "מסמך נוכחות מחיר לשעה ורשימת שעות"
    assert classify_text(text) == "TYPE_A"


def test_classify_type_b():
    text = "טקסט עם 125% שעות נוס ושבת"
    assert classify_text(text) == "TYPE_B"
