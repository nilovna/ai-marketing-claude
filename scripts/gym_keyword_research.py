#!/usr/bin/env python3
"""
Gym Keyword Research Utility for MisFit Montreal

Generates seed keyword lists, clusters them by intent and topic,
and produces a prioritized keyword map for content planning.

Usage:
    python3 gym_keyword_research.py [--niche NICHE] [--location LOCATION] [--output OUTPUT]

Example:
    python3 gym_keyword_research.py --niche "gym" --location "montreal" --output keywords.json
"""

import json
import sys
import argparse
from datetime import datetime
from itertools import product as itertools_product


# Seed keyword patterns for gym/fitness businesses
KEYWORD_TEMPLATES = {
    "local_intent": [
        "{niche} in {location}",
        "{niche} near me {location}",
        "best {niche} in {location}",
        "best {niche} {location}",
        "{niche} {location} prices",
        "{niche} {location} reviews",
        "cheapest {niche} in {location}",
        "{niche} {location} membership",
        "24 hour {niche} {location}",
        "{niche} {location} free trial",
        "women's {niche} {location}",
        "personal trainer {location}",
        "group fitness classes {location}",
        "crossfit {location}",
        "boxing gym {location}",
        "yoga studio {location}",
    ],
    "neighborhood_variants": [
        "{niche} {neighborhood}",
        "best {niche} {neighborhood}",
        "fitness classes {neighborhood}",
        "{niche} near {neighborhood}",
    ],
    "informational": [
        "how to start going to the {niche}",
        "beginner {niche} workout routine",
        "best exercises for {goal}",
        "{muscle} workout for beginners",
        "how many times a week should i go to the {niche}",
        "{niche} etiquette for beginners",
        "what to bring to the {niche}",
        "best time to go to the {niche}",
        "how to use {equipment}",
        "{niche} anxiety tips",
        "how long should a {niche} session be",
        "is it ok to go to the {niche} every day",
    ],
    "goal_based": [
        "how to lose weight at the {niche}",
        "how to build muscle at the {niche}",
        "how to get stronger at the {niche}",
        "{niche} workout for weight loss",
        "{niche} routine for muscle gain",
        "best {niche} exercises for {goal}",
        "how to get a flat stomach at the {niche}",
        "toning exercises at the {niche}",
        "how to lose belly fat at the {niche}",
    ],
    "comparison": [
        "{niche} vs home workout",
        "crossfit vs {niche}",
        "personal trainer vs group classes",
        "{niche} membership vs drop in",
        "morning vs evening {niche}",
        "free weights vs machines",
        "cardio vs weights for {goal}",
    ],
    "commercial": [
        "{niche} membership cost",
        "how much does a {niche} membership cost",
        "{niche} membership deals",
        "personal training prices {location}",
        "group fitness class prices",
        "is a {niche} membership worth it",
        "best {niche} membership deals {location}",
    ],
    "seasonal": [
        "new year {niche} routine",
        "summer body workout plan",
        "winter workout motivation",
        "spring fitness challenge",
        "back to {niche} after break",
        "holiday weight gain {niche} plan",
    ],
    "problem_aware": [
        "back pain exercises {niche}",
        "knee friendly exercises {niche}",
        "exercises for bad posture",
        "how to fix {problem} at the {niche}",
        "{niche} workout for seniors",
        "{niche} exercises for beginners over 40",
        "low impact {niche} exercises",
        "exercises for desk workers",
    ],
}

MONTREAL_NEIGHBORHOODS = [
    "plateau mont-royal",
    "mile end",
    "villeray",
    "rosemont",
    "outremont",
    "downtown montreal",
    "old montreal",
    "griffintown",
    "little italy montreal",
    "ndg notre-dame-de-grace",
    "verdun",
    "saint-henri",
    "hochelaga",
    "ahuntsic",
    "cote-des-neiges",
    "westmount",
    "pointe-saint-charles",
    "mile-ex",
    "jean-talon",
    "parc-extension",
]

FITNESS_GOALS = [
    "weight loss",
    "muscle gain",
    "toning",
    "strength",
    "flexibility",
    "endurance",
    "stress relief",
    "better posture",
    "general fitness",
]

MUSCLE_GROUPS = [
    "chest",
    "back",
    "shoulders",
    "arms",
    "biceps",
    "triceps",
    "legs",
    "glutes",
    "core",
    "abs",
    "full body",
]

GYM_EQUIPMENT = [
    "treadmill",
    "elliptical",
    "rowing machine",
    "cable machine",
    "smith machine",
    "squat rack",
    "bench press",
    "dumbbells",
    "kettlebells",
    "battle ropes",
    "pull up bar",
    "leg press",
]

PROBLEMS = [
    "shoulder pain",
    "lower back pain",
    "knee pain",
    "poor flexibility",
    "muscle imbalance",
    "weight loss plateau",
    "gym intimidation",
    "no motivation",
]

FUNNEL_STAGES = {
    "local_intent": "decision",
    "neighborhood_variants": "decision",
    "informational": "awareness",
    "goal_based": "consideration",
    "comparison": "consideration",
    "commercial": "decision",
    "seasonal": "awareness",
    "problem_aware": "awareness",
}

CONTENT_TYPES = {
    "local_intent": "landing_page",
    "neighborhood_variants": "location_page",
    "informational": "blog_post",
    "goal_based": "guide",
    "comparison": "comparison_post",
    "commercial": "landing_page",
    "seasonal": "blog_post",
    "problem_aware": "blog_post",
}

DIFFICULTY_ESTIMATES = {
    "local_intent": "medium",
    "neighborhood_variants": "low",
    "informational": "medium",
    "goal_based": "medium-high",
    "comparison": "medium",
    "commercial": "high",
    "seasonal": "low-medium",
    "problem_aware": "low",
}


def generate_keywords(niche="gym", location="montreal"):
    """Generate the full keyword universe for a gym in a specific location."""
    keywords = []

    for category, templates in KEYWORD_TEMPLATES.items():
        for template in templates:
            # Base keyword
            base_vars = {
                "niche": niche,
                "location": location,
            }

            # Generate neighborhood variants
            if category == "neighborhood_variants":
                for neighborhood in MONTREAL_NEIGHBORHOODS:
                    kw = template.format(
                        niche=niche,
                        neighborhood=neighborhood,
                    )
                    keywords.append({
                        "keyword": kw,
                        "category": category,
                        "funnel_stage": FUNNEL_STAGES[category],
                        "content_type": CONTENT_TYPES[category],
                        "difficulty": DIFFICULTY_ESTIMATES[category],
                        "neighborhood": neighborhood,
                    })
                continue

            # Generate goal variants
            if "{goal}" in template:
                for goal in FITNESS_GOALS:
                    kw = template.format(goal=goal, **base_vars)
                    keywords.append({
                        "keyword": kw,
                        "category": category,
                        "funnel_stage": FUNNEL_STAGES[category],
                        "content_type": CONTENT_TYPES[category],
                        "difficulty": DIFFICULTY_ESTIMATES[category],
                        "goal": goal,
                    })
                continue

            # Generate muscle group variants
            if "{muscle}" in template:
                for muscle in MUSCLE_GROUPS:
                    kw = template.format(muscle=muscle, **base_vars)
                    keywords.append({
                        "keyword": kw,
                        "category": category,
                        "funnel_stage": FUNNEL_STAGES[category],
                        "content_type": CONTENT_TYPES[category],
                        "difficulty": DIFFICULTY_ESTIMATES[category],
                        "muscle_group": muscle,
                    })
                continue

            # Generate equipment variants
            if "{equipment}" in template:
                for equipment in GYM_EQUIPMENT:
                    kw = template.format(equipment=equipment, **base_vars)
                    keywords.append({
                        "keyword": kw,
                        "category": category,
                        "funnel_stage": FUNNEL_STAGES[category],
                        "content_type": CONTENT_TYPES[category],
                        "difficulty": DIFFICULTY_ESTIMATES[category],
                        "equipment": equipment,
                    })
                continue

            # Generate problem variants
            if "{problem}" in template:
                for problem in PROBLEMS:
                    kw = template.format(problem=problem, **base_vars)
                    keywords.append({
                        "keyword": kw,
                        "category": category,
                        "funnel_stage": FUNNEL_STAGES[category],
                        "content_type": CONTENT_TYPES[category],
                        "difficulty": DIFFICULTY_ESTIMATES[category],
                        "problem": problem,
                    })
                continue

            # Standard keyword
            try:
                kw = template.format(**base_vars)
            except KeyError:
                kw = template.format(niche=niche, location=location,
                                     goal="", muscle="", equipment="",
                                     problem="", neighborhood="")

            keywords.append({
                "keyword": kw,
                "category": category,
                "funnel_stage": FUNNEL_STAGES[category],
                "content_type": CONTENT_TYPES[category],
                "difficulty": DIFFICULTY_ESTIMATES[category],
            })

    return keywords


def cluster_keywords(keywords):
    """Group keywords into content clusters for hub-and-spoke architecture."""
    clusters = {}

    # Group by category first
    for kw in keywords:
        cat = kw["category"]
        if cat not in clusters:
            clusters[cat] = {
                "name": cat.replace("_", " ").title(),
                "funnel_stage": FUNNEL_STAGES[cat],
                "content_type": CONTENT_TYPES[cat],
                "difficulty": DIFFICULTY_ESTIMATES[cat],
                "keywords": [],
            }
        clusters[cat]["keywords"].append(kw["keyword"])

    return clusters


def generate_content_hubs():
    """Generate recommended content hub structures."""
    hubs = [
        {
            "pillar": "Complete Guide to Starting at the Gym in Montreal",
            "pillar_keyword": "gym guide montreal",
            "spokes": [
                "Beginner Gym Workout Routine: Your First 30 Days",
                "Gym Etiquette: The Unwritten Rules Every Beginner Should Know",
                "What to Bring to the Gym: Essential Gym Bag Checklist",
                "How to Choose the Right Gym in Montreal",
                "Gym Anxiety: How to Feel Confident as a Beginner",
                "Best Time to Go to the Gym in Montreal (Crowd Analysis)",
                "How to Use Every Machine in the Gym (Visual Guide)",
                "Your First Personal Training Session: What to Expect",
            ],
        },
        {
            "pillar": "The Science-Based Guide to Weight Loss Through Exercise",
            "pillar_keyword": "gym workout for weight loss",
            "spokes": [
                "Cardio vs Weights for Weight Loss: What Science Says",
                "Best Gym Exercises for Burning Fat Fast",
                "How to Break Through a Weight Loss Plateau",
                "Nutrition Basics for Gym-Goers: What to Eat Before & After",
                "Why the Scale Lies: Better Ways to Track Progress",
                "HIIT vs Steady-State Cardio: Which Burns More Fat?",
                "Strength Training for Weight Loss (Yes, It Works)",
                "How Many Times Per Week Should You Work Out?",
            ],
        },
        {
            "pillar": "Strength Training 101: Build Muscle the Right Way",
            "pillar_keyword": "strength training guide",
            "spokes": [
                "The Best Compound Exercises for Total Body Strength",
                "How to Squat Properly: Form Guide for Beginners",
                "Deadlift Guide: Technique, Benefits, and Common Mistakes",
                "Upper Body Workout: Best Exercises for Chest, Back & Arms",
                "How to Build a Weekly Training Program",
                "Progressive Overload: The Key to Getting Stronger",
                "Recovery Guide: Rest Days, Sleep, and Stretching",
                "Free Weights vs Machines: Which Is Better?",
            ],
        },
        {
            "pillar": "Fitness in Montreal: Your Complete Local Guide",
            "pillar_keyword": "fitness montreal guide",
            "spokes": [
                "Best Gyms in Montreal: Honest Comparison Guide",
                "Best Running Routes in Montreal (By Distance)",
                "Outdoor Workout Spots in Montreal for Every Season",
                "Montreal Fitness Events Calendar [Year]",
                "Group Fitness Classes in Montreal: What to Try",
                "Montreal Gym Prices Compared: What to Expect",
                "Winter Workout Guide: Staying Fit in Montreal's Cold",
                "Best Healthy Restaurants Near MisFit Montreal",
            ],
        },
        {
            "pillar": "Exercise for Pain Relief and Injury Prevention",
            "pillar_keyword": "exercises for pain relief",
            "spokes": [
                "Best Exercises for Lower Back Pain Relief",
                "Knee-Friendly Gym Exercises for Every Fitness Level",
                "Fix Your Posture: Exercises for Desk Workers",
                "Shoulder Pain? These Exercises Can Help",
                "How to Warm Up Properly (and Why Most People Skip It)",
                "Mobility Exercises Every Gym-Goer Needs",
                "Foam Rolling Guide: When, How, and Why",
                "When to Push Through Pain vs When to Rest",
            ],
        },
    ]
    return hubs


def generate_report(niche="gym", location="montreal"):
    """Generate the complete keyword research report."""
    keywords = generate_keywords(niche, location)
    clusters = cluster_keywords(keywords)
    hubs = generate_content_hubs()

    report = {
        "generated": datetime.now().isoformat(),
        "business": f"MisFit Montreal",
        "niche": niche,
        "location": location,
        "summary": {
            "total_keywords": len(keywords),
            "categories": len(clusters),
            "content_hubs": len(hubs),
            "neighborhoods_covered": len(MONTREAL_NEIGHBORHOODS),
        },
        "keywords_by_category": clusters,
        "content_hubs": hubs,
        "priority_keywords": {
            "quick_wins": [
                kw for kw in keywords
                if kw["difficulty"] in ("low", "low-medium")
            ][:20],
            "high_value": [
                kw for kw in keywords
                if kw["funnel_stage"] == "decision"
            ][:20],
            "content_opportunities": [
                kw for kw in keywords
                if kw["content_type"] == "blog_post"
            ][:30],
        },
        "neighborhoods": MONTREAL_NEIGHBORHOODS,
        "metadata": {
            "goals_covered": FITNESS_GOALS,
            "muscle_groups_covered": MUSCLE_GROUPS,
            "equipment_covered": GYM_EQUIPMENT,
            "problems_addressed": PROBLEMS,
        },
    }

    return report


def main():
    parser = argparse.ArgumentParser(
        description="Generate keyword research for a gym business"
    )
    parser.add_argument(
        "--niche", default="gym", help="Business niche (default: gym)"
    )
    parser.add_argument(
        "--location", default="montreal", help="Location (default: montreal)"
    )
    parser.add_argument(
        "--output", default=None, help="Output file (default: stdout)"
    )
    parser.add_argument(
        "--format", choices=["json", "summary"], default="json",
        help="Output format (default: json)"
    )

    args = parser.parse_args()
    report = generate_report(args.niche, args.location)

    if args.format == "summary":
        print(f"Keyword Research Report: MisFit Montreal")
        print(f"=" * 50)
        print(f"Total keywords generated: {report['summary']['total_keywords']}")
        print(f"Content hubs: {report['summary']['content_hubs']}")
        print(f"Neighborhoods: {report['summary']['neighborhoods_covered']}")
        print()
        print("Content Hubs:")
        for hub in report["content_hubs"]:
            print(f"\n  Pillar: {hub['pillar']}")
            for spoke in hub["spokes"]:
                print(f"    - {spoke}")
        print()
        print(f"Quick Win Keywords (top 10):")
        for kw in report["priority_keywords"]["quick_wins"][:10]:
            print(f"  - {kw['keyword']} [{kw['funnel_stage']}]")
        print()
        print(f"High Value Keywords (top 10):")
        for kw in report["priority_keywords"]["high_value"][:10]:
            print(f"  - {kw['keyword']} [{kw['funnel_stage']}]")
    else:
        output = json.dumps(report, indent=2, ensure_ascii=False)
        if args.output:
            with open(args.output, "w") as f:
                f.write(output)
            print(f"Report saved to {args.output}")
        else:
            print(output)


if __name__ == "__main__":
    main()
