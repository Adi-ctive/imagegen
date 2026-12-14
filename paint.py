r"""Local image generation on the laptop GPU (RTX 4050, 6 GB).

Usage:
  .venv\Scripts\python paint.py jobs.json
jobs.json:
  {"model": "dreamshaper-xl" | "sdxl-turbo", "style": "words added to every prompt", "negative": "...",
   "jobs": [{"out": "out/x.png", "prompt": "...", "w": 1024, "h": 1024, "seed": 1,
             "svg": "svg/covers/x.svg", "strength": 0.6}]}
A job with "svg" repaints that code-drawn art (keeps its layout and colours), strength 0 keeps the
SVG exactly and 1 ignores it. A job without "svg" draws from the prompt alone.
Models live in models/<name>, downloaded with fetch_model.sh.
"""
import io
import json
import os
import re
import sys
import time

import resvg_py
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image, DPMSolverSinglestepScheduler
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))

# Per-model sampling settings from each model card.
MODELS = {
    "sdxl-turbo": {"steps": 4, "img_steps": 8, "cfg": 0.0, "size": 512},
    # DreamShaper XL Lightning: DPM++ SDE Karras, 4 to 6 steps, CFG 2.
    "dreamshaper-xl": {"steps": 6, "img_steps": 10, "cfg": 2.0, "size": 1024},
}


def svg_png(path, w, h):
    svg = open(path, encoding="utf-8").read()
    svg = re.sub(r'style="[^"]*"', "", svg, count=1)
    # The dotted jaali overlay turns into noise once repainted.
    svg = re.sub(r'<rect[^>]*fill="url\(#jaali[^"]*\)"[^>]*/>', "", svg)
    svg = svg.replace("<svg ", f'<svg width="{w}" height="{h}" ', 1)
    data = resvg_py.svg_to_bytes(svg_string=svg, width=w, height=h)
    return Image.open(io.BytesIO(bytes(data))).convert("RGB")


def main(path):
    spec = json.load(open(path, encoding="utf-8"))
    name = spec.get("model", "dreamshaper-xl")
    cfg = MODELS[name]
    style, negative = spec.get("style", ""), spec.get("negative")
    t2i = AutoPipelineForText2Image.from_pretrained(os.path.join(HERE, "models", name), dtype=torch.float16, variant="fp16")
    if name == "dreamshaper-xl":
        t2i.scheduler = DPMSolverSinglestepScheduler.from_config(t2i.scheduler.config, use_karras_sigmas=True)
    t2i.enable_model_cpu_offload()
    t2i.vae.enable_slicing()
    i2i = AutoPipelineForImage2Image.from_pipe(t2i)
    for j in spec["jobs"]:
        t = time.time()
        w, h = j.get("w", cfg["size"]), j.get("h", cfg["size"])
        args = dict(
            prompt=j["prompt"] + (", " + style if style else ""),
            negative_prompt=j.get("negative", negative) if cfg["cfg"] > 1 else None,
            guidance_scale=cfg["cfg"],
            generator=torch.Generator("cpu").manual_seed(j.get("seed", 0)),
        )
        out = os.path.join(HERE, j["out"])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        if "svg" in j:
            src = svg_png(os.path.join(HERE, j["svg"]), w, h)
            if j.get("save_src"):
                src.save(out.replace(".png", "_src.png"))
            img = i2i(image=src, strength=j.get("strength", 0.6), num_inference_steps=j.get("steps", cfg["img_steps"]), **args).images[0]
        else:
            img = t2i(width=w, height=h, num_inference_steps=j.get("steps", cfg["steps"]), **args).images[0]
        img.save(out)
        print(f"{j['out']}  {time.time() - t:.1f}s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
