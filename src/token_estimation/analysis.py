import csv
import json
import math
import random
from itertools import combinations
from statistics import StatisticsError, correlation, mean, median


def collect(base, uncached=False):
    rows = []
    for f in sorted(base.glob("*/*/*/execute.json")):
        e = json.loads(f.with_name("estimate.json").read_text())
        a = json.loads(f.read_text())
        if uncached:
            for phase in (a, e):
                if "tokens" in phase:
                    phase["tokens"] -= phase["cached_input_tokens"]
        task, model, rep = f.relative_to(base).parts[:3]
        r = {
            "task": task,
            "model": model,
            "rep": rep,
            "level": task.split("-")[0],
            "forecast": e["status"],
            "execution": a["status"],
            "actual": a.get("tokens"),
            "overhead": e.get("tokens"),
        }
        for k in ("p10", "p50", "p90"):
            r[k] = e.get(k)
        for k in (
            "ratio",
            "error",
            "covered",
            "cost_share",
            "global_error",
            "level_error",
        ):
            r[k] = None
        if a["status"] == e["status"] == "ok":
            v = e["p50"] / r["actual"]
            r.update(
                ratio=v,
                error=abs(math.log(v)),
                covered=int(e["p10"] <= r["actual"] <= e["p90"]),
                cost_share=r["overhead"] / r["actual"],
            )
        rows.append(r)
    for r in rows:
        if r["error"] is None:
            continue
        for k in ("global", "level"):
            train = [
                q["actual"]
                for q in rows
                if q["execution"] == "ok"
                and q["model"] == r["model"]
                and q["task"] != r["task"]
                and (k == "global" or q["level"] == r["level"])
            ]
            if train:
                r[k + "_error"] = abs(math.log(median(train) / r["actual"]))
    return rows


def bootstrap(a, b, rng):
    keys = sorted(a.keys() & b.keys())
    if len(keys) < 2:
        return "insufficient tasks"

    def diff(draw):
        return median(v for k in draw for v in a[k]) - median(
            v for k in draw for v in b[k]
        )

    vals = sorted(diff(rng.choices(keys, k=len(keys))) for _ in range(2000))
    return f"{diff(keys):.3f} [{vals[49]:.3f}, {vals[1949]:.3f}] ({len(keys)} tasks)"


def report(base, cfg):
    rows = collect(base)
    if not rows:
        raise SystemExit("No completed pairs")
    write_report(base, cfg, rows, False)
    try:
        secondary = collect(base, uncached=True)
    except KeyError as exc:
        if exc.args != ("cached_input_tokens",):
            raise
        print("Skipping secondary analysis because cache counts are missing")
        return
    folder = base / "uncached"
    folder.mkdir(exist_ok=True)
    write_report(folder, cfg, secondary, True)
    with (base / "report.md").open("a") as f:
        f.write("\n[Secondary analysis excluding cached input](uncached/report.md)\n")


def write_report(base, cfg, rows, uncached):
    with (base / "trials.csv").open("w") as f:
        w = csv.DictWriter(f, fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)
    lines = [
        "# Forecasts compared with uncached usage"
        if uncached
        else "# Token forecast accuracy",
        "",
        (
            "The original forecasts target total tokens. This sensitivity check subtracts cached input from both execution and forecasting usage. It does not measure billing or direct forecasts of uncached usage."
            if uncached
            else "Usage includes cached input."
        ),
        "",
        "Only accepted solutions with valid forecasts enter accuracy metrics. Lower absolute log error is better. Ratios below one indicate underestimation.",
        "",
        "|Model|Level|Passed / attempts|Valid forecasts|Scored|Median absolute log error|Median absolute % error|Median ratio|Within 25%|Within 2×|Spearman|80% coverage|Median overhead|Global baseline log error|Level baseline log error|Median max/min actual|",
        "|" + "---|" * 16,
    ]
    groups = {}
    rng = random.Random(cfg["seed"])
    for m in cfg["models"]:
        for level in ["all", "easy", "medium", "hard"]:
            rr = [r for r in rows if r["model"] == m and level in ("all", r["level"])]
            if not rr:
                continue
            good = [r for r in rr if r["error"] is not None]
            fields = [
                m,
                level,
                f"{sum(r['execution'] == 'ok' for r in rr)}/{len(rr)}",
                sum(r["forecast"] == "ok" for r in rr),
                len(good),
            ]
            if good:

                def col(k, good=good):
                    return [r[k] for r in good if r[k] != None]

                v = col("ratio")
                try:
                    rho = round(
                        correlation(col("actual"), col("p50"), method="ranked"), 3
                    )
                except StatisticsError:
                    rho = "NA"
                spread = []
                for t in {r["task"] for r in rr}:
                    a = [
                        r["actual"]
                        for r in rr
                        if r["task"] == t and r["execution"] == "ok"
                    ]
                    if len(a) > 1:
                        spread.append(max(a) / min(a))
                fields.extend(
                    [
                        round(median(col("error")), 3),
                        f"{median(abs(x - 1) for x in v):.1%}",
                        round(median(v), 3),
                        f"{mean(0.75 <= x <= 1.25 for x in v):.1%}",
                        f"{mean(0.5 <= x <= 2 for x in v):.1%}",
                        rho,
                        f"{mean(col('covered')):.1%}",
                        f"{median(col('cost_share')):.1%}",
                        *[
                            round(median(a), 3) if a else "NA"
                            for a in [col("global_error"), col("level_error"), spread]
                        ],
                    ]
                )
                if level == "all":
                    for k in ["error", "global_error", "level_error"]:
                        g = groups[m, k] = {}
                        for r in good:
                            if r[k] != None:
                                g.setdefault(r["task"], []).append(r[k])
            lines.append("|" + "|".join(map(str, fields)) + "|")
    lines += [
        "",
        "## Paired median log error differences with 95% task bootstrap intervals",
        "",
    ]
    for (m, k), g in groups.items():
        if k != "error":
            lines.append(f"- {m} minus {k} — " + bootstrap(groups[m, "error"], g, rng))
    for a, b in combinations([m for m, k in groups if k == "error"], 2):
        lines.append(
            f"- {a} minus {b} — "
            + bootstrap(groups[a, "error"], groups[b, "error"], rng)
        )
    if (base.parent if uncached else base).name == "pilot":
        costs = [
            r["actual"] + r["overhead"] for r in rows if r["actual"] and r["overhead"]
        ]
        if len(costs) == 9:
            lines += [
                "",
                f"Projected full run including forecasts — {round(mean(costs) * 90 * cfg['repeats']):,} tokens",
            ]
        else:
            lines += ["", "Incomplete pilot. No projection available."]
    (base / "report.md").write_text("\n".join(lines) + "\n")
    html = """<!doctype html><meta charset=utf-8><title>Forecasts</title>
 <style>body{font:16px system-ui;margin:4%}svg{width:100%}circle:hover{stroke:black;stroke-width:3}</style>
 <h1>Accepted trials</h1><select id="metric"><option>Forecast vs actual (log axes)</option><option>Absolute log error by trial</option><option>80% intervals relative to actual (log scale)</option></select>
 <select id="level"><option>all</option><option>easy</option><option>medium</option><option>hard</option></select><p id="legend"></p><svg viewBox="0 0 900 420"></svg>
 <script>const rows=DATA, models=[...new Set(rows.map(r=>r.model))], colors=['#0369a1','#c2410c','#15803d'];
 legend.innerHTML=models.map((m,i)=>'<b style="color:'+colors[i]+'">'+m+'</b>').join(' &nbsp; ');
 function draw(){
 let d=rows.filter(r=>r.error!==null&&(level.value=='all'||r.level==level.value)), mode=metric.selectedIndex,
 max=Math.max(1,...d.map(r=>mode==0?Math.log(Math.max(r.p50,r.actual)):mode==1?r.error:Math.max(Math.abs(Math.log(r.p10/r.actual)),Math.abs(Math.log(r.p90/r.actual))))),
 y=v=>380-350*v/max, s='<path stroke="#999" fill="none" d="M75 30V380H875 '+(mode==0?'M75 380L875 30':mode==2?'M75 205H875':'')+'"/>';
 for(let i=0;i<=4;i++){let v=max*i/4,label=mode==1?v.toFixed(2):Math.exp(mode==2?2*v-max:v).toPrecision(3);s+='<text x="0" y="'+y(v)+'">'+label+'</text>';if(!mode)s+='<text x="'+(50+200*i)+'" y="405">'+label+'</text>'}
 d.forEach((r,i)=>{let x=75+800*(mode?(i+.5)/d.length:Math.log(r.actual)/max),c=colors[models.indexOf(r.model)],f=n=>y((Math.log(n/r.actual)+max)/2);
 if(mode==2)s+='<path stroke="'+c+'" d="M'+x+' '+f(r.p10)+'V'+f(r.p90)+'"/>';
 s+='<circle fill="'+c+'" cx="'+x+'" cy="'+(mode==2?f(r.p50):y(mode?r.error:Math.log(r.p50)))+'" r="4"><title>'+r.task+' '+r.model+' predicted '+r.p50+' actual '+r.actual+'</title></circle>'});
 document.querySelector('svg').innerHTML=s}
 metric.onchange=level.onchange=draw;draw()</script>"""
    if uncached:
        html = html.replace(
            "Accepted trials", "Total forecasts vs uncached execution tokens"
        )
    (base / "charts.html").write_text(html.replace("DATA", json.dumps(rows)))
    print(base / "report.md")
