# Run your ComfyUI workflows on a rented GPU

**What you'll do:** install the free Ukiyo GPU extension, rent a GPU from inside ComfyUI, and run an image workflow and a video workflow on it. Your ComfyUI stays on your own computer; only the heavy work runs on the rented GPU.

**Time:** about 20 minutes, most of it waiting for the GPU and the first model download.
**Cost:** about $0.20 in our test for one image workflow and one 5-second video on an RTX 4090. You need $5 to start, because that is the smallest card top-up. You set a cap, and the session cannot cost more than the cap.
**Tested on:** macOS, ComfyUI 0.48.0. Windows and Linux are not tested yet.

- Extension: [Ukiyo GPU on the Comfy Registry](https://registry.comfy.org/nodes/ukiyo-gpu)
- Source: [github.com/ukiyocompute/ukiyo-comfyui](https://github.com/ukiyocompute/ukiyo-comfyui) (MIT)
- Reference: [docs.u-kiyo.ai/guides/comfyui](https://docs.u-kiyo.ai/guides/comfyui)

![A 2048 x 2048 image made in this guide: Flux Schnell, upscaled on the rented GPU](example-output.jpg)

## 1. Install the extension

1. In ComfyUI open **Manager**, then **Custom Nodes Manager**.
2. Search **Ukiyo GPU**, press **Install**, and restart ComfyUI.

Or by hand:

```bash
git clone https://github.com/ukiyocompute/ukiyo-comfyui ComfyUI/custom_nodes/ukiyo-comfyui
```

A **Ukiyo GPU** tab with a lightning icon appears in the sidebar. Nothing is added to your Python environment.

## 2. Create an account and add $5

1. Open the **Ukiyo GPU** tab.
2. Tick the Terms box, set a spending limit for this login ($5.00 or more) and press **Create account**.
3. Type `5.00`, press **Add funds**, and pay on Stripe's page. Come back to ComfyUI; the balance shows $5.00.

There is no API key to copy and nothing to paste.

## 3. Start a GPU session

1. Choose a GPU. An RTX 4090 (24 GB) is enough for everything in this guide.
2. Set **Session cap** to `1.00`. Leave idle minutes at 10.
3. Press **Start GPU session** and wait for **Ready** (3 to 10 minutes in our tests). Billing starts when the GPU is active, not while you wait.

If the panel says the GPU cannot be rented at that cap, choose the next GPU in the list or raise the cap. Nothing is charged for a refusal.

## 4. Make an image

1. Open **Templates**, search **Flux Schnell**, and open the text-to-image template.
2. ComfyUI warns that the model is missing on your computer. Close the warning. You do not need the model locally.
3. Press **Run on Ukiyo** in the panel (not the normal Run button).

The first run downloads the 17 GB model on the GPU, which took 4 to 5 minutes. The image then appears in the panel and in your normal `ComfyUI/output` folder.

Change the prompt and press **Run on Ukiyo** again. This time it takes about 15 seconds.

## 5. Make a video

1. Open **Templates**, search **Wan 2.2 5B**, and open the text/image-to-video template. Close the missing-model warning.
2. Press **Run on Ukiyo** in the same session.

The models (18 GB) downloaded in about 2 minutes and the 5-second 1280 x 704 clip rendered in about 3 minutes. It plays in the panel and is saved to your output folder.

## 6. Use your own custom nodes and models

Open one of your own workflows and press **Run on Ukiyo**.

- **Custom nodes:** the packs your workflow uses are copied from your `custom_nodes` folder and installed on the GPU. Two packs took 38 seconds in our test.
- **Your own models:** a model without a public download link is uploaded from your models folder. The panel tells you the size and asks first, because upload time is billed. A 67 MB upscale model took 29 seconds.

Both happen once per session. Logins, `.env` files and private keys inside a custom node folder are not copied.

## 7. Stop

Press **Stop session**. A few minutes later the panel shows the **Final charge**.

If you forget, the session stops itself after 10 idle minutes, and it can never pass the cap, even if your computer is off.

## What it cost us

| Run | GPU | Time | Final charge |
|---|---|---|---|
| Three Flux images and one Wan 2.2 video | RTX 4090, $0.84/h | 18 minutes | $0.16 |
| Flux image with two custom node packs and an uploaded model, run twice | RTX 6000 Ada, $1.24/h | 11 minutes | $0.35 |

Prices are live and change; the panel shows the current hourly price before you start. The final charge is GPU time plus data transfer (model downloads and uploads are charged by volume), all inside your cap.

## Limits to know

- Partner API nodes do not run on a rented GPU.
- Gated Hugging Face models need the file on your computer (it is then uploaded).
- The GPU's disk is 50 GB.
- Nothing is kept between sessions: models download again in a new session.

## Help

- [ComfyUI guide in the Ukiyo docs](https://docs.u-kiyo.ai/guides/comfyui)
- [Issues](https://github.com/ukiyocompute/ukiyo-comfyui/issues)
- [Support](https://docs.u-kiyo.ai/essentials/support)
