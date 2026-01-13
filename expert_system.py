rules = [
    ({"engine_not_starting", "headlights_dim"}, "battery_issue"),
    ({"engine_overheating", "coolant_leak"}, "radiator_problem"),
    ({"brake_noise", "brake_pedal_soft"}, "brake_system_fault"),
    ({"battery_issue"}, "check_battery_connections"),
    ({"radiator_problem"}, "stop_vehicle_and_refill_coolant"),
    ({"brake_system_fault"}, "visit_service_center"),
]

facts = set()
reasoning_log = []

def forward_chaining():
    new_info = True
    while new_info:
        new_info = False
        for condition, conclusion in rules:
            if condition.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                reasoning_log.append(f"Applied rule: IF {condition} THEN {conclusion}")
                new_info = True


print("Enter observed vehicle symptoms (comma separated):")
user_input = input().lower().replace(" ", "").split(",")

for symptom in user_input:
    facts.add(symptom)

# ----------- Inference Process -----------
forward_chaining()




# Output--
print("\n Reasoning Process ")
for step in reasoning_log:
    print(step)

print("\n Final Diagnosis ")
for f in facts:
    print(f)
