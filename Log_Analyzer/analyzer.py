# analyzer.py
# Run SQL queries and build report.txt.

import sqlite3

DB_NAME = "logs.db"
REPORT_FILE = "report.txt"


def run_query(cursor, sql, params=()):
    """Helper: run a query and return all rows."""
    cursor.execute(sql, params)
    return cursor.fetchall()


def collect_stats(cursor):
    """Run all analytical SQL queries and return a dict of results."""
    stats = {}

    # 1. Total entries
    stats["total"] = run_query(cursor, "SELECT COUNT(*) FROM logs")[0][0]

    # 2. Unique IPs
    stats["unique_ips"] = run_query(
        cursor, "SELECT COUNT(DISTINCT ip) FROM logs"
    )[0][0]

    # 3. Success / Failed counts
    stats["success"] = run_query(
        cursor, "SELECT COUNT(*) FROM logs WHERE status = 'SUCCESS'"
    )[0][0]
    stats["failed"] = run_query(
        cursor, "SELECT COUNT(*) FROM logs WHERE status = 'FAILED'"
    )[0][0]

    # 4. Failures per IP (sorted desc)
    stats["failures_by_ip"] = run_query(cursor, """
        SELECT ip, COUNT(*) AS fail_count
        FROM logs
        WHERE status = 'FAILED'
        GROUP BY ip
        ORDER BY fail_count DESC
    """)

    # 5. Failure rate per IP (percentage of total requests from that IP)
    stats["fail_rate_per_ip"] = run_query(cursor, """
        SELECT ip,
               COUNT(*) AS total_requests,
               SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) AS fails,
               ROUND(
                   100.0 * SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) / COUNT(*),
                   1
               ) AS fail_pct
        FROM logs
        GROUP BY ip
        ORDER BY fail_pct DESC
    """)

    return stats


def build_report(stats):
    """Format the report as a string."""
    lines = []
    lines.append("=" * 55)
    lines.append(f"{'LOG ANALYSIS REPORT (SQL)':^55}")
    lines.append("=" * 55)

    lines.append(f"Total entries      : {stats['total']}")
    lines.append(f"Unique IPs         : {stats['unique_ips']}")
    lines.append(f"Successful requests: {stats['success']}")
    lines.append(f"Failed requests    : {stats['failed']}")
    if stats["total"] > 0:
        rate = stats["failed"] / stats["total"] * 100
        lines.append(f"Overall fail rate  : {rate:.1f}%")

    lines.append("-" * 55)
    lines.append("FAILED ATTEMPTS PER IP (SQL GROUP BY)")
    lines.append("-" * 55)
    if stats["failures_by_ip"]:
        for ip, count in stats["failures_by_ip"]:
            lines.append(f"  {ip:<20} → {count} failed")
        top_ip, top_count = stats["failures_by_ip"][0]
        lines.append("-" * 55)
        lines.append(f"🚨 Top offender: {top_ip} ({top_count} failures)")
    else:
        lines.append("  No failed attempts 🎉")

    lines.append("-" * 55)
    lines.append("FAILURE RATE PER IP")
    lines.append("-" * 55)
    lines.append(f"  {'IP':<20} {'Total':>6} {'Fails':>6} {'Fail %':>8}")
    for ip, total, fails, pct in stats["fail_rate_per_ip"]:
        lines.append(f"  {ip:<20} {total:>6} {fails:>6} {pct:>7.1f}%")

    lines.append("=" * 55)
    return "\n".join(lines)


def main():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    stats = collect_stats(cursor)
    report = build_report(stats)

    print(report)
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report + "\n")
    print(f"\n✅ Report saved to '{REPORT_FILE}'")

    conn.close()


if __name__ == "__main__":
    main()