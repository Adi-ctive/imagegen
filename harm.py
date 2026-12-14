"""Guided ground pass around a composited car. The car pixels are never repainted.
usage: .venv\Scripts\python harm.py <scene_dir> <tag> "<prompt>" <strength> <seed>
reads <tag>.png and <tag>_car.png, writes <tag>_ai.png"""
import sys, os
import numpy as np, torch
from PIL import Image, ImageFilter
from diffusers import AutoPipelineForImage2Image, DPMSolverSinglestepScheduler

sd, tag, prompt, strength, seed = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
comp = Image.open(os.path.join(sd, tag + '.png')).convert('RGB'); W, H = comp.size
alpha = np.asarray(Image.open(os.path.join(sd, tag + '_car.png')))[..., 3]
solid = Image.fromarray(((alpha > 250) * 255).astype(np.uint8))

pipe = AutoPipelineForImage2Image.from_pretrained(os.path.join(os.path.dirname(__file__), 'models', 'dreamshaper-xl'), dtype=torch.float16, variant='fp16')
pipe.scheduler = DPMSolverSinglestepScheduler.from_config(pipe.scheduler.config, use_karras_sigmas=True)
pipe.enable_model_cpu_offload(); pipe.vae.enable_slicing()
small = comp.resize((1344, 768), Image.LANCZOS)
img = pipe(prompt=prompt + ', professional automotive photograph, photorealistic, sharp focus',
           negative_prompt='cartoon, cgi, text, watermark, blurry, deformed, extra vehicles, people',
           image=small, strength=strength, num_inference_steps=12, guidance_scale=2.0,
           generator=torch.Generator('cpu').manual_seed(seed)).images[0].resize((W, H), Image.LANCZOS)

# mask: ground in a band around the lower half of the car, never the car itself
ys = np.where(np.asarray(solid).any(1))[0]; mid = ys.min() + (ys.max() - ys.min()) * 0.55
ring = solid.filter(ImageFilter.MaxFilter(91))
m = np.asarray(ring, np.float32) / 255
m[: int(mid)] = 0
m = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28))
keep = solid.filter(ImageFilter.MaxFilter(3))
m = np.asarray(m, np.float32) / 255 * (1 - np.asarray(keep, np.float32) / 255)
out = np.asarray(comp, np.float32) * (1 - m[..., None]) + np.asarray(img, np.float32) * m[..., None]
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(os.path.join(sd, tag + '_ai.png'))
print('saved', tag)
