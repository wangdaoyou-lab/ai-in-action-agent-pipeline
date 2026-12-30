#!/usr/bin/env python3
"""
Bounty Pre-Flight Auditor — Open-Source & Superteam Earn EV Scanner
Part of the "Zero-to-Shipped AI Agent Pipeline" submission for Superteam Ukraine (AI in Action).

What it does (read-only, zero external dependencies):
1. Queries Superteam Earn public listings and ranks live bounties by
   Reward-to-Competition Ratio (Prize Pool / Current Submissions).
2. Audits any GitHub repository's recent PR merge rate so builders don't waste
   hours on dead or non-merging "phantom bounty" repos.

Usage:
  python3 scripts/bounty_preflight_audit.py
  python3 scripts/bounty_preflight_audit.py --repo bad-antics/lateralus-lang
"""

import argparse
import json
import os
import shutil
import subprocess
import urllib.request
from datetime import datetime, timezone

UA = {"User-Agent": "ai-in-action-bounty-auditor/1.0"}


def fetch_json(url: str, extra_headers=None):
    headers = dict(UA)
    if extra_headers:
        headers.update(extra_headers)
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def scan_superteam(limit: int = 20):
    url = f"https://superteam.fun/api/listings?take={limit}"
    listings = fetch_json(url)
    scored = []
    for item in listings:
        reward = float(item.get("rewardAmount") or 0)
        subs = int((item.get("_count") or {}).get("Submission") or 0)
        ev_score = reward / max(subs, 1)
        scored.append({
            "title": item.get("title", "Untitled"),
            "reward": reward,
            "token": item.get("token", ""),
            "submissions": subs,
            "ev_per_entry": round(ev_score, 2),
            "deadline": str(item.get("deadline", ""))[:10],
            "url": f"https://superteam.fun/earn/listing/{item.get('slug', '')}",
        })
    scored.sort(key=lambda x: x["ev_per_entry"], reverse=True)
    return scored


def audit_github_repo(repo: str):
    endpoint = f"repos/{repo}/pulls?state=closed&per_page=15"
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        prs = fetch_json(
            f"https://api.github.com/{endpoint}",
            {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
        )
    elif shutil.which("gh"):
        out = subprocess.check_output(["gh", "api", endpoint], text=True)
        prs = json.loads(out)
    else:
        prs = fetch_json(f"https://api.github.com/{endpoint}", {"Accept": "application/vnd.github+json"})

    total = len(prs)
    merged = sum(1 for pr in prs if pr.get("merged_at"))
    external_merged = sum(
        1 for pr in prs
        if pr.get("merged_at") and pr.get("author_association") not in ("OWNER", "MEMBER")
    )
    return {
        "repo": repo,
        "recent_closed_prs": total,
        "merged_prs": merged,
        "external_merged_prs": external_merged,
        "merge_rate_pct": round((merged / total) * 100, 1) if total else 0.0,
        "verdict": "HEALTHY" if external_merged >= 2 else "CAUTION (low external merge rate)",
    }


def main():
    parser = argparse.ArgumentParser(description="Pre-flight auditor for Superteam Earn & GitHub bounties")
    parser.add_argument("--repo", help="Optional GitHub repo to audit (owner/name)")
    args = parser.parse_args()

    print(f"=== Bounty Pre-Flight Audit ({datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}) ===\n")
    print("1) Live Superteam Earn Listings (Ranked by Prize Pool / Submissions):")
    try:
        rows = scan_superteam()
        for idx, r in enumerate(rows, 1):
            print(
                f"  {idx}. [{r['reward']:.0f} {r['token']} | {r['submissions']} entries | "
                f"EV~${r['ev_per_entry']}/entry | due {r['deadline']}]\n"
                f"     {r['title']}\n     {r['url']}"
            )
    except Exception as exc:
        print(f"  [!] Failed to fetch Superteam Earn: {exc}")

    if args.repo:
        print(f"\n2) GitHub Repo Merge-Health Audit ({args.repo}):")
        try:
            res = audit_github_repo(args.repo)
            for k, v in res.items():
                print(f"  - {k}: {v}")
        except Exception as exc:
            print(f"  [!] Failed to audit {args.repo}: {exc}")


if __name__ == "__main__":
    main()
