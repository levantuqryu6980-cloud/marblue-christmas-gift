import base64
import importlib.util
import json
import os
import sys

SKILL = r"C:\Program Files\WorkBuddy\versions\5.12.3\resources\app.asar.unpacked\resources\plugins\workbuddy-builtin\skills\buddy-multimodal-generation\scripts\buddy-multimodal-generation.py"
spec = importlib.util.spec_from_file_location("mmgen", SKILL)
mm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mm)

BASE = os.path.dirname(os.path.abspath(__file__))
TOKEN = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("MM_TOKEN", "")

PROMPTS = {
    "boy": "A cute chibi anime boy plush figurine, fluffy silver-lavender hair with two curly ram horns and sheep ears, big blue eyes, gentle smile, white short-sleeve t-shirt and blue denim overalls with cargo pockets, barefoot, soft vinyl collectible art toy, full body standing, smooth rounded sculpt",
    "cat": "A cute fluffy calico cat plush figurine sitting upright, cream white fur with warm brown and black patches, big amber eyes, pink nose, large bushy brown tail curled to the side, soft vinyl collectible art toy, full body, smooth rounded sculpt",
}

kind = sys.argv[1]
views = []
for vt, fn in [("left_front", f"{kind}_front.png"), ("right", f"{kind}_side.png"), ("back", f"{kind}_back.png")]:
    with open(os.path.join(BASE, fn), "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    views.append({"ViewType": vt, "ViewImageUrl": "data:image/png;base64," + b64})

body = mm._build_3d_body(
    prompt="",
    model="3.1",
    image_base64=views[0]["ViewImageUrl"].split(",", 1)[1],
    enable_pbr=True,
    face_count=200000,
)
cfg = mm._PROVIDER_MAP["3d"]
print(f"[INFO] Submitting {kind} 3D job...", file=sys.stderr)
submit = mm._call_api(mm._DEFAULT_ENDPOINT, cfg["provider"], cfg["service"], cfg["version"], cfg["submit_action"], body, TOKEN)
job_id = submit.get("JobId")
if not job_id:
    print(json.dumps(submit, ensure_ascii=False))
    sys.exit(2)
print(f"[INFO] Job: {job_id}", file=sys.stderr)
result = mm._poll_job(mm._DEFAULT_ENDPOINT, cfg["provider"], cfg["service"], cfg["version"], cfg["query_action"], job_id, TOKEN, 5, 900)
out = mm._format_output(result, job_id=job_id)
with open(os.path.join(BASE, f"{kind}_3d_result.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print(json.dumps(out, ensure_ascii=False))
