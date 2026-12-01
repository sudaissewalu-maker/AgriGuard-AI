from risk import indicator

def test_normal_values():
    assert indicator(25, 55)["level"] == "no_demo_flag"

def test_high_ambient_temperature():
    assert indicator(36, 55)["level"] == "watch"

def test_both_demo_rules():
    assert indicator(36, 85)["level"] == "attention"
