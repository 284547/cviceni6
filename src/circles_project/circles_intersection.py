from circles_stats import has_intersection
from src.circles_project.circles_intersection_draw import draw_data

circle_1 = {"x": 0, "y": 0, "r": 3}
circle_2 = {"x": 4, "y": 0, "r": 2}

result = has_intersection(circle_1, circle_2)

if result["intersects"]:
    print(f"Kružnice se protínají. Počet průniků: {result['intersections_count']}.")
else:
    print("Kružnice se neprotínají.")

draw_data(circle_1, circle_2)