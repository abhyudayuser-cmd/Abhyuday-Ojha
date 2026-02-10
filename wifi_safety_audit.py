#!/usr/bin/env python3
"""A defensive Wi-Fi security helper.

This script does NOT crack Wi-Fi networks.
It provides basic educational checks to improve security on networks you own
or are explicitly authorized to assess.
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass


@dataclass
class PasswordAssessment:
    score: int
    verdict: str
    feedback: list[str]


def assess_password_strength(password: str) -> PasswordAssessment:
    """Return a simple strength assessment for a Wi-Fi passphrase."""
    feedback: list[str] = []
    score = 0

    if len(password) >= 16:
        score += 3
    elif len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 12-16 characters for better resistance.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add digits.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Add special characters.")

    common = {"password", "12345678", "qwerty", "letmein", "admin123"}
    if password.lower() in common:
        score = max(0, score - 3)
        feedback.append("Avoid common passwords.")

    if score >= 7:
        verdict = "Strong"
    elif score >= 5:
        verdict = "Moderate"
    else:
        verdict = "Weak"

    return PasswordAssessment(score=score, verdict=verdict, feedback=feedback)


def print_security_checklist() -> None:
    checklist = [
        "Use WPA3-Personal when available (or WPA2-AES if WPA3 is unavailable).",
        "Disable WPS on the router.",
        "Use a long, unique passphrase (12+ characters, ideally 16+).",
        "Update router firmware regularly.",
        "Change default router admin username/password.",
        "Use a guest network for untrusted/IoT devices.",
        "Enable automatic disconnect for unknown devices.",
        "Review connected devices periodically.",
    ]

    print("Wi-Fi Defensive Security Checklist")
    print("=" * 34)
    for idx, item in enumerate(checklist, start=1):
        print(f"{idx}. {item}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Educational Wi-Fi security helper for defensive use only. "
            "Use only on networks you own or are authorized to assess."
        )
    )
    parser.add_argument(
        "--password",
        type=str,
        help="Evaluate the strength of a Wi-Fi passphrase.",
    )
    parser.add_argument(
        "--checklist",
        action="store_true",
        help="Print a basic defensive Wi-Fi hardening checklist.",
    )

    args = parser.parse_args()

    if not args.password and not args.checklist:
        parser.print_help()
        return

    if args.password:
        result = assess_password_strength(args.password)
        print("Passphrase assessment")
        print("=" * 21)
        print(f"Score: {result.score}/7")
        print(f"Verdict: {result.verdict}")
        if result.feedback:
            print("Suggestions:")
            for tip in result.feedback:
                print(f"- {tip}")

    if args.checklist:
        if args.password:
            print()
        print_security_checklist()


if __name__ == "__main__":
    main()
