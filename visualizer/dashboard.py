from flask import Flask, render_template, jsonify
import json
import os
from collections import defaultdict

app = Flask(__name__)

REPORTS_PATH = os.path.join(os.path.dirname(__file__), '../reports/latest_news_report.json')
AGENTS_PATH = os.path.join(os.path.dirname(__file__), '../data/agents.json')

@app.route('/')
def index():
    reports = []
    try:
        with open(REPORTS_PATH, "r") as f:
            for line in f:
                reports.append(json.loads(line))
    except FileNotFoundError:
        reports = []
    return render_template("index.html", reports=reports)

@app.route('/api/agents')
def get_agents():
    with open(AGENTS_PATH) as f:
        agents = json.load(f)
    return jsonify(agents)

@app.route('/api/reports/<report_id>')
def get_report(report_id):
    with open(REPORTS_PATH) as f:
        reports = [json.loads(line) for line in f]
    report = next((r for r in reports if str(r.get('id', '')) == str(report_id)), None)
    if report:
        return jsonify(report)
    return jsonify({"error": "Not found"}), 404

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

@app.route('/api/analytics')
def api_analytics():
    timeline = {}
    tags = {}
    confidence = {}
    sources = {}
    try:
        with open(REPORTS_PATH) as f:
            for line in f:
                report = json.loads(line)
                day = report.get('Timestamp', '')[:10]
                timeline[day] = timeline.get(day, 0) + 1
                for tag in report.get('Tags', []):
                    tags[tag] = tags.get(tag, 0) + 1
                conf = int(report.get('Confidence', 0))
                confidence[conf] = confidence.get(conf, 0) + 1
                src = report.get('Source', 'Unknown')
                sources[src] = sources.get(src, 0) + 1
    except FileNotFoundError:
        pass
    timeline_labels = sorted(timeline.keys())
    timeline_counts = [timeline[k] for k in timeline_labels]
    tag_labels = sorted(tags.keys())
    tag_counts = [tags[k] for k in tag_labels]
    conf_labels = sorted(confidence.keys())
    conf_counts = [confidence[k] for k in conf_labels]
    src_labels = sorted(sources.keys())
    src_counts = [sources[k] for k in src_labels]
    return jsonify({
        'timeline': {'labels': timeline_labels, 'counts': timeline_counts},
        'tags': {'labels': tag_labels, 'counts': tag_counts},
        'confidence': {'labels': conf_labels, 'counts': conf_counts},
        'sources': {'labels': src_labels, 'counts': src_counts}
    })

@app.route('/api/reputation')
def api_reputation():
    orgs = {}
    try:
        with open(REPORTS_PATH) as f:
            for line in f:
                report = json.loads(line)
                org = report.get('Org') or report.get('Indicator') or 'Unknown'
                industry = report.get('Industry', 'Unknown')
                confidence = int(report.get('Confidence', 0))
                tags = report.get('Tags', [])
                if org not in orgs:
                    orgs[org] = {
                        'industry': industry,
                        'volume': 0,
                        'confidence_sum': 0,
                        'tags': {},
                    }
                orgs[org]['volume'] += 1
                orgs[org]['confidence_sum'] += confidence
                for tag in tags:
                    orgs[org]['tags'][tag] = orgs[org]['tags'].get(tag, 0) + 1
    except FileNotFoundError:
        pass
    leaderboard = []
    for org, data in orgs.items():
        avg_conf = data['confidence_sum'] / data['volume'] if data['volume'] else 0
        top_tags = sorted(data['tags'], key=data['tags'].get, reverse=True)[:3]
        leaderboard.append({
            'org': org,
            'industry': data['industry'],
            'volume': data['volume'],
            'avg_confidence': round(avg_conf, 2),
            'top_tags': top_tags
        })
    leaderboard = sorted(leaderboard, key=lambda x: x['volume'], reverse=True)
    return jsonify({'leaderboard': leaderboard})

@app.route('/api/reputation')
def get_reputation():
    with open(REPORTS_PATH) as f:
        reports = [json.loads(line) for line in f]
    org_stats = defaultdict(lambda: {"volume": 0, "confidence": [], "tags": set(), "industry": None})
    for r in reports:
        org = r.get("target", {}).get("org")
        industry = r.get("target", {}).get("industry")
        if org:
            org_stats[org]["volume"] += 1
            org_stats[org]["confidence"].append(r.get("confidence", 0))
            org_stats[org]["tags"].update(r.get("tags", []))
            org_stats[org]["industry"] = industry
    leaderboard = []
    for org, stats in org_stats.items():
        leaderboard.append({
            "org": org,
            "industry": stats["industry"] or "Unknown",
            "volume": stats["volume"],
            "confidence_avg": round(sum(stats["confidence"]) / len(stats["confidence"]), 1) if stats["confidence"] else 0,
            "top_tags": list(stats["tags"])[:5]
        })
    return jsonify(leaderboard)

@app.route('/reputation')
def reputation():
    return render_template('reputation.html')

@app.route('/agents')
def agents():
    return render_template('agents.html')

@app.route('/report-explorer')
def report_explorer():
    return render_template('report_explorer.html')

@app.route('/audit-trail')
def audit_trail():
    return render_template('audit_trail.html')

@app.route('/settings')
def settings():
    return render_template('settings.html')

if __name__ == '__main__':
    app.run(debug=True)
