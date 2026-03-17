from circles_stats import has_intersection, radius_sum

def run_tests():
    assert radius_sum(1.5, 2.5) == 4.0
    print("Test radius_sum: OK")

    c1 = {"x": 0, "y": 0, "r": 3}
    c2 = {"x": 4, "y": 0, "r": 2}
    assert has_intersection(c1, c2)["intersections_count"] == 2
    print("Test Běžný: OK")

    print("Spouštím test s očekávanou chybou...")
    c1 = {"x": 0, "y": 0, "r": 2}
    c2 = {"x": 4, "y": 0, "r": 2}
    expected = 99
    assert has_intersection(c1, c2)["intersections_count"] == expected

if __name__ == "__main__":
    try:
        run_tests()
    except AssertionError as e:
        print(f"TEST SELHAL! Funkce vrátila jiný výsledek, než jsme čekali.")