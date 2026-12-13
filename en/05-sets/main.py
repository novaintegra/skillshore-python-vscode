# Lesson 5: sets (no duplicates, no order)
tags = ["python", "sql", "python", "ai", "sql"]
unique = set(tags)
print(unique, len(unique))            # duplicates disappear

ana = {"python", "sql", "excel"}
luis = {"python", "ai", "docker"}

print(ana | luis)    # union: everything
print(ana & luis)    # intersection: what both share
print(ana - luis)    # difference: only Ana's
print(ana ^ luis)    # symmetric difference: what they do not share

unique.add("docker")
unique.discard("sql")
print("ai" in unique, {"python"} <= ana)   # membership and subset

# Real use: which skills is a candidate missing for a role?
required = {"python", "sql", "docker", "git"}
candidate = {"python", "git", "excel"}
print("Missing:", sorted(required - candidate))
