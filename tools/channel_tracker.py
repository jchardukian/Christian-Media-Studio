"""Weekly competitor/peer channel tracker (metadata only, $0).

Reads   data/research/channels.json
Appends data/research/channel_snapshots.jsonl   (one JSON line per video per run)
Prints  a short weekly summary: new uploads per channel, cadence, top new
        videos by views, and views velocity since the previous snapshot.

Sources (all free, public, metadata only; no video or audio is downloaded):
  - YouTube RSS feeds: the channel feed plus the Shorts-only (UUSH...) and
    long-form-only (UULF...) upload playlists. Each gives the latest 15
    uploads with exact publish time and an exact view count.
  - Subscriber count: `yt-dlp --flat-playlist` on the channel's Shorts tab
    (1 entry). YouTube shows it rounded (e.g. 84.1K). Skipped with --no-subs
    or when yt-dlp is not installed.
  - TikTok (only for channels with "tiktok_handle"): follower / video / like
    counts read from the public profile page. Best effort; often blocked.

Usage:
  python3 tools/channel_tracker.py               # snapshot + summary
  python3 tools/channel_tracker.py --summary     # summary from existing snapshots only
  python3 tools/channel_tracker.py --days 7 --no-subs
"""
import argparse, datetime as dt, json, pathlib, re, shutil, statistics, subprocess, sys
import urllib.request, xml.etree.ElementTree as ET
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHANNELS = ROOT / "data/research/channels.json"
SNAPS = ROOT / "data/research/channel_snapshots.jsonl"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "m": "http://search.yahoo.com/mrss/"}
UA = "Mozilla/5.0 (compatible; channel-tracker/1.0)"
try:
    from zoneinfo import ZoneInfo
    CT = ZoneInfo("America/Chicago")
except Exception:  # pragma: no cover
    CT = dt.timezone(dt.timedelta(hours=-6))


def get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=timeout).read()


def rss(query, kind):
    """Return list of video dicts from one RSS feed, or [] if the feed 404s
    (e.g. a channel with no Shorts has no UUSH playlist)."""
    try:
        root = ET.fromstring(get("https://www.youtube.com/feeds/videos.xml?" + query))
    except Exception:
        return []
    out = []
    for e in root.findall("a:entry", NS):
        st = e.find("m:group/m:community/m:statistics", NS)
        link = e.find("a:link", NS).get("href")
        out.append({
            "video_id": e.find("yt:videoId", NS).text,
            "title": e.find("a:title", NS).text,
            "published": e.find("a:published", NS).text,
            "views": int(st.get("views")) if st is not None and st.get("views") else None,
            "kind": kind if kind != "any" else ("short" if "/shorts/" in link else "unknown"),
        })
    return out


def channel_videos(cid):
    tail = cid[2:]
    vids = {}
    for v in rss("channel_id=" + cid, "any"):
        vids[v["video_id"]] = v
    for kind, pre in (("short", "UUSH"), ("long", "UULF")):
        for v in rss("playlist_id=" + pre + tail, kind):
            vids[v["video_id"]] = v  # playlist kind wins over "unknown"
    return sorted(vids.values(), key=lambda v: v["published"], reverse=True)


def youtube_subs(ch):
    if not shutil.which("yt-dlp"):
        return None
    url = (f"https://www.youtube.com/{ch['youtube_handle']}" if ch.get("youtube_handle")
           else f"https://www.youtube.com/channel/{ch['channel_id']}")
    for tab in ("/shorts", "/videos", ""):
        try:
            r = subprocess.run(["yt-dlp", "--skip-download", "--flat-playlist", "--playlist-items", "1",
                                "-J", url + tab], capture_output=True, text=True, timeout=90)
            if r.returncode == 0 and r.stdout.strip():
                n = json.loads(r.stdout).get("channel_follower_count")
                if n is not None:
                    return n
        except Exception:
            pass
    return None


def tiktok_counts(handle):
    try:
        t = get(f"https://www.tiktok.com/@{handle}").decode("utf-8", "ignore")
    except Exception:
        return None
    out = {}
    for k in ("followerCount", "videoCount", "heartCount"):
        m = re.search(rf'"{k}":(\d+)', t)
        if m:
            out[k] = int(m.group(1))
    return out or None


def load_snaps():
    rows = []
    if SNAPS.exists():
        for line in SNAPS.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rows.append(json.loads(line))
    return rows


def take_snapshot(channels, want_subs):
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    stamp = now.isoformat()
    n = 0
    with SNAPS.open("a", encoding="utf-8") as f:
        for ch in channels:
            subs = youtube_subs(ch) if want_subs else None
            tik = tiktok_counts(ch["tiktok_handle"]) if ch.get("tiktok_handle") else None
            vids = channel_videos(ch["channel_id"])
            if not vids:
                print(f"  ! no RSS data for {ch['name']}", file=sys.stderr)
            for v in vids:
                row = {"snapshot_at": stamp, "channel": ch["name"], "channel_id": ch["channel_id"],
                       "group": ch.get("group"), "subs": subs, **v}
                if tik:
                    row["tiktok"] = tik
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
                n += 1
            print(f"  {ch['name']:<28} subs={subs if subs is not None else '-':<9} videos={len(vids)}"
                  + (f" tiktok={tik}" if tik else ""), file=sys.stderr)
    print(f"Appended {n} rows at {stamp} to {SNAPS.relative_to(ROOT)}", file=sys.stderr)


def fmt(n):
    if n is None:
        return "-"
    return f"{n/1e6:.1f}M" if n >= 1e6 else f"{n/1e3:.1f}K" if n >= 1e4 else f"{n:,}"


def summary(rows, days):
    if not rows:
        print("No snapshots yet.")
        return
    stamps = sorted({r["snapshot_at"] for r in rows})
    last = stamps[-1]
    prev = stamps[-2] if len(stamps) > 1 else None
    now = dt.datetime.fromisoformat(last)
    cutoff = now - dt.timedelta(days=days)
    cur = [r for r in rows if r["snapshot_at"] == last]
    before = {(r["video_id"]): r for r in rows if r["snapshot_at"] == prev} if prev else {}
    hrs = (now - dt.datetime.fromisoformat(prev)).total_seconds() / 3600 if prev else None

    print(f"# Channel tracker summary  (snapshot {last[:16]}Z; window {days} d"
          + (f"; previous snapshot {prev[:16]}Z, {hrs:.0f} h earlier)" if prev else "; first snapshot, no velocity yet)"))
    print("\n## Cadence per channel (from RSS: latest 15 Shorts + 15 long-forms; * = feed full, rate from its span)")
    print(f"{'channel':<28}{'subs':>8}{'new S':>6}{'new L':>6}{'S/wk 30d':>9}{'L/wk 30d':>9}"
          f"{'med views new':>14}  usual CT post time")
    by = defaultdict(list)
    for r in cur:
        by[r["channel"]].append(r)
    for ch, vs in by.items():
        def pub(r):
            return dt.datetime.fromisoformat(r["published"])
        new = [r for r in vs if pub(r) >= cutoff]
        d30 = [r for r in vs if pub(r) >= now - dt.timedelta(days=30)]

        def rate(is_short):
            # Uploads per week over 30 d. A feed holds only 15 items, so when all
            # 15 fall inside 30 d, use 15 / (span of the feed) instead: "*" marks it.
            k = [r for r in vs if (r["kind"] == "short") == is_short]
            n30 = sum(pub(r) >= now - dt.timedelta(days=30) for r in k)
            if len(k) >= 15 and n30 == len(k):
                span = max((now - pub(k[-1])).total_seconds() / 86400, 1)
                return f"{len(k) / span * 7:.1f}*"
            return f"{n30 / 30 * 7:.1f}"
        med = statistics.median([r["views"] or 0 for r in new]) if new else None
        hours = defaultdict(int)
        for r in d30:
            hours[pub(r).astimezone(CT).strftime("%H:00")] += 1
        top_h = ", ".join(f"{h} x{c}" for h, c in sorted(hours.items(), key=lambda x: -x[1])[:2])
        subs = vs[0].get("subs")
        print(f"{ch[:27]:<28}{fmt(subs):>8}{sum(r['kind']=='short' for r in new):>6}"
              f"{sum(r['kind']!='short' for r in new):>6}{rate(True):>9}{rate(False):>9}{fmt(med):>14}  {top_h}")
        if vs[0].get("tiktok"):
            print(f"{'':<28}TikTok: {vs[0]['tiktok']}")

    print(f"\n## Top new uploads (published in the last {days} d) by views")
    new_all = [r for r in cur if dt.datetime.fromisoformat(r["published"]) >= cutoff]
    for r in sorted(new_all, key=lambda r: -(r["views"] or 0))[:12]:
        age_d = max((now - dt.datetime.fromisoformat(r["published"])).total_seconds() / 86400, 0.1)
        print(f"  {fmt(r['views']):>7}  {(r['views'] or 0)/age_d:>9,.0f}/day  {r['kind']:<7} "
              f"{r['channel'][:18]:<18} {r['published'][:10]}  {r['title'][:70]}")

    print("\n## Views velocity since previous snapshot (top 12)")
    if not prev:
        print("  (needs two snapshots; run again next week)")
    else:
        vel = []
        for r in cur:
            p = before.get(r["video_id"])
            if p and r["views"] is not None and p["views"] is not None:
                vel.append(((r["views"] - p["views"]) / hrs * 24, r))
        for v, r in sorted(vel, key=lambda x: -x[0])[:12]:
            print(f"  +{v:>10,.0f}/day  {fmt(r['views']):>7}  {r['channel'][:18]:<18} {r['title'][:70]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--summary", action="store_true", help="only print the summary from existing snapshots")
    ap.add_argument("--no-subs", action="store_true", help="skip yt-dlp subscriber lookups (faster)")
    ap.add_argument("--days", type=int, default=7, help="window for 'new uploads' (default 7)")
    ap.add_argument("--group", help="only snapshot channels in this group")
    a = ap.parse_args()
    channels = json.loads(CHANNELS.read_text(encoding="utf-8"))["channels"]
    if a.group:
        channels = [c for c in channels if c.get("group") == a.group]
    if not a.summary:
        take_snapshot(channels, not a.no_subs)
    summary(load_snaps(), a.days)


if __name__ == "__main__":
    main()
