import subprocess, json, os
def render_svg(svg, out, width=760):
    d = "/tmp/svgtest"
    j = os.path.join(d, "in.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(j, "w") as f:
        json.dump({"svg": svg, "out": out, "width": width}, f)
    subprocess.run(["node", os.path.join(d, "r.js"), j], check=True)
