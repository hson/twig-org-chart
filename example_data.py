import random


def _member_names(rng, prefix, count):
    return [f"{prefix} Member {i + 1}" for i in range(count)]


def generate_example_org_chart(seed=42):
    rng = random.Random(seed)

    nodes = [
        {
            "id": "org_root",
            "name": "Example Community Organization",
            "head": "Executive Lead",
            "members": _member_names(rng, "Board", 6),
            "parentId": None,
            "size": 200,
            "tags": ["Board"],
        },
    ]

    top_level_teams = [
        ("operations", "Operations Team"),
        ("programs", "Programs Team"),
        ("events", "Events Team"),
        ("marketing", "Marketing Team"),
        ("partnerships", "Partnerships Team"),
        ("support", "Volunteer Support Team"),
    ]

    for team_id, team_name in top_level_teams:
        nodes.append(
            {
                "id": team_id,
                "name": team_name,
                "head": f"{team_name} Lead",
                "members": _member_names(rng, team_name.split()[0], rng.randint(2, 4)),
                "parentId": "org_root",
                "size": 140,
            }
        )

    subteams = [
        ("operations_planning", "Planning", "operations"),
        ("operations_facilities", "Facilities", "operations"),
        ("programs_youth", "Youth Program", "programs"),
        ("programs_adult", "Adult Program", "programs"),
        ("events_logistics", "Event Logistics", "events"),
        ("events_speakers", "Speaker Coordination", "events"),
        ("marketing_web", "Web & Content", "marketing"),
        ("marketing_social", "Social Media", "marketing"),
        ("support_onboarding", "Volunteer Onboarding", "support"),
        ("support_scheduling", "Volunteer Scheduling", "support"),
    ]

    for node_id, node_name, parent_id in subteams:
        nodes.append(
            {
                "id": node_id,
                "name": node_name,
                "head": f"{node_name} Lead",
                "members": _member_names(rng, node_name.split()[0], rng.randint(1, 3)),
                "parentId": parent_id,
                "size": 130,
            }
        )

    return nodes
