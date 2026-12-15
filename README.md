# AI tools for Reels: video, image, audio and text

A directory of the tools behind a science Reel: what each one is, how to use it with Claude Code, Codex, ChatGPT and other AI assistants, and which ones are free.

## Contents

1. [What is a tool?](#1-what-is-a-tool)
2. [How does an AI agent know which tool to call from my request? Do I have to name it?](#2-how-does-an-ai-agent-know-which-tool-to-call-from-my-request-do-i-have-to-name-it)
3. [Can an AI agent use every type of tool from my request?](#3-can-an-ai-agent-use-every-type-of-tool-from-my-request)
4. [Tool types and AI assistants](#4-tool-types-and-ai-assistants)
5. [Video tools](#5-video-tools)
6. [Image tools](#6-image-tools)
7. [Audio tools](#7-audio-tools)
8. [Text tools](#8-text-tools)
9. [Composition tools](#9-composition-tools)

## 1. What is a tool?

A **tool** is any program, model, skill, server or service that you or an AI assistant use to **create**, **read** or **edit** media: video, images, audio or text. Each tool has one **type** (section 4), which decides how you run it and what each AI assistant can do with it.

- **Create (generator):** makes something new, for example a clip from a prompt or a voiceover from a script.
- **Read:** understands existing media, for example a transcript, scene cuts or text pulled from a PDF.
- **Edit (update):** changes media you already have, for example cutting silences, removing a background or translating captions.
- **Composition:** combines video, images, audio and text into one finished file.

**How the tables are ordered:** free, open-source and well-known tools come first, then paid services. "Free" tools can still need a GPU, an LLM API key or a paid model license for commercial use, so check each README and license.

## 2. How does an AI agent know which tool to call from my request? Do I have to name it?

**Short answer: usually no, but naming it makes the choice certain.**

When a session starts, the agent gets a short menu, not the full tools:

1. **Skills:** only the `name` and `description` lines from each installed `SKILL.md`. The rest of the skill is read only when it is needed.
2. **MCP servers:** each connected server lists its tools, with a name, a description and the inputs it takes.
3. **Built-in tools:** shell commands, file reading and editing, and web search, depending on the agent.

The agent reads your request, compares it with those descriptions and picks the best match. For example, "make a narrated explainer of this paper" matches a skill whose description says "arXiv paper to a narrated explainer video". It then loads that skill's full instructions and follows them.

Command-line tools, code libraries and AI models are different, because they are not on the menu. The agent can only use them through the shell. It uses one if it already knows it (FFmpeg, Whisper, ImageMagick), if a skill tells it to, or if you name it.

| Situation | Do you need to name the tool? |
|---|---|
| One skill or MCP tool clearly matches your request | No. "Make a 45-second Reel script about black holes" is enough when /ig-reel is installed. |
| Several installed tools could do the job (Kokoro, Piper and ElevenLabs all make voiceovers) | Yes, name the one you want, or the agent picks for you. |
| The tool is a command-line tool, library or model with no skill | Yes, or the agent may write its own code instead: "Use WhisperX for the timestamps." |
| You always want the same choice | Write it once in `CLAUDE.md` (Claude Code), `AGENTS.md` (Codex) or `GEMINI.md` (Gemini CLI), for example "For voiceover always use Kokoro, voice af_heart". |

**Ways to call a tool explicitly:**

- **Claude Code:** `/ig-reel black holes in 45 seconds`, or "use the hyperframes skill".
- **Codex:** `$ig-reel black holes in 45 seconds`.
- **Any agent:** "use the ComfyUI MCP server to render this", or "use FFmpeg to crop this to 9:16".

A good skill description does most of the work. If an agent keeps missing a skill, the description is usually too vague. Rewrite it to say what the skill does and when to use it.

## 3. Can an AI agent use every type of tool from my request?

**Short answer: only tools that are installed, connected and allowed. The agent cannot reach anything it was not given.**

| Tool type | Can a coding agent (Claude Code, Codex, Gemini CLI) use it? | What it needs | Can a chat app (Claude, ChatGPT) use it? |
|---|---|---|---|
| **Agent skill** | Yes | The skill folder in the agent's skills directory (section 4) | Yes, if uploaded in Skills settings, but only inside its cloud sandbox |
| **MCP server** | Yes | Added to the agent's config: `claude mcp add` in Claude Code, `config.toml` in Codex, `settings.json` in Gemini CLI | Hosted servers only, added as connectors. Claude Desktop can also run local servers |
| **AI video, image or audio model** | Yes, through the shell | Installed on your computer, model weights downloaded, and usually an NVIDIA GPU | No. It can only give instructions |
| **Local LLM** | Yes, through its local API | Ollama running | No |
| **Local app with a web page** | Partly: it can install and start the app, and call its API if it has one | The app running; an MCP server (as for ComfyUI) lets the agent control it fully | No |
| **Code library or framework** | Yes | The library installed (`pip install` or `npm install`); the agent can install it for you | Partly: a few libraries such as Matplotlib and Pillow run in the sandbox |
| **Command-line tool** | Yes | The tool installed and on your PATH | Partly: small jobs on uploaded files in the sandbox |
| **Desktop editor** | Only with a bridge: an MCP server or plugin (GIMP, Krita, Photoshop), a scripting interface (Blender, darktable-cli), or computer-use tools that click in the app | The app installed, plus the bridge | No. Some chat apps offer an agent or computer-use mode, which is slower and less reliable |
| **Web service** | Only through its API or MCP server | An account and API key, or an OAuth sign-in | Only if the service has a connector |
| **Built-in image or video model** | Only through the provider's API, a skill or an MCP server | An API key | Yes, but only in its own app: GPT Image in ChatGPT, Nano Banana in Gemini |

**What can still stop the agent:**

- **Permissions:** coding agents ask before running commands or editing files. If you deny a command, that tool is off for that step.
- **Hardware:** a model that needs 24 GB of GPU memory will not run on a GTX 1650 laptop, whatever the agent tries.
- **Network and keys:** paid services fail without a key or credits. Some sandboxes block websites.
- **Sandbox limits:** chat apps cannot reach your files, GPU or local apps.

**Rule of thumb:** use a chat app to plan, research and write. Use a coding agent with the tools installed to make and edit the actual files.

## 4. Tool types and AI assistants

Coding agents (Claude Code, Codex, Gemini CLI) run things on your computer. Chat apps (Claude, ChatGPT) plan, write and run small jobs, but cannot use your GPU or local files.

| Tool type | Examples | Claude Code · Codex · Gemini CLI | Claude app · ChatGPT | Other AI tools |
|---|---|---|---|---|
| **Agent skill (SKILL.md)** | HyperFrames, Manim Skill, /ig-reel, canvas-design | Say "Install this skill: [GitHub link]", then describe what you want. The agent reads the skill, writes the code, renders the file and checks it. | Can load a zipped skill from Skills settings, but runs it in a cloud sandbox without your GPU or files. Good for scripts, plans and code-drawn images. | Cursor, OpenClaw and Gemini CLI read the same skill folders. |
| **MCP server** | Short Video Maker, ComfyUI MCP, GIMP MCP, ElevenLabs MCP, arXiv MCP | Add it as an MCP server (for example `claude mcp add`) and the agent calls its tools directly. | Claude Desktop connects to local MCP servers; hosted ones work in Claude and ChatGPT as connectors. ChatGPT needs developer mode for custom servers. | Cursor and n8n can call the same MCP or REST endpoints. |
| **AI video model (needs a GPU)** | Wan 2.2, LTX-Video, HunyuanVideo, SadTalker, MuseTalk | Ask the agent to clone the repo, install it, download the weights and run one test clip. It can then batch prompts and stitch clips with FFmpeg. | Cannot run the model. Ask for install steps, prompts and settings, then run them yourself or on Colab or RunPod. | ComfyUI loads most of these models as nodes. |
| **AI image model (needs a GPU)** | FLUX, Qwen-Image, InstantID, Real-ESRGAN, LaMa | Ask the agent to clone the repo, install it, download the weights and make one test image. It can then batch prompts from a file. | Cannot run the model. Ask for install steps, prompts and settings. | ComfyUI, Fooocus and InvokeAI load most of these models in one app. |
| **AI audio model** | Whisper, Kokoro, Piper, Chatterbox, Demucs, ACE-Step | Ask the agent to install it and turn Script.txt into Voiceover.wav, transcribe audio into word timestamps, or clean a recording. | Cannot run it. Ask for script timing, pronunciation notes and settings. | TTS-WebUI and ComfyUI load many audio models in one app. |
| **Local LLM (text model)** | Ollama | The agent can call a local model for offline drafts, or point apps like MoneyPrinterTurbo at it. | Not needed: the chat app is already the model. | Open WebUI gives Ollama a chat page. |
| **Local app with a web page** | MoneyPrinterTurbo, ComfyUI, Fooocus, Kokon, Open WebUI | Ask the agent to install and start it, then open the address it prints in your browser. | Write the topic, script, prompts or edit instructions in chat, then paste them into the app. | Many of these apps call an LLM. Set an OpenAI, Gemini, Anthropic or Ollama key in the app’s settings. |
| **Code library or framework** | Remotion, Manim, Matplotlib, Pillow, MoviePy, PaperQA | Describe the result and the agent writes and runs the code, then checks the MP4, PNG or text. | Claude and ChatGPT can run Matplotlib and Pillow in their sandbox and hand back the image. Video rendering needs a coding agent. | Any assistant can write the code; run it locally for large batches. |
| **Command-line tool** | FFmpeg, auto-editor, ImageMagick, Marker, Pandoc | Describe the job in plain words and the agent writes and runs the command on your files, then checks the result. | Both can write the exact command, and run small jobs on uploaded files. | Use a coding agent when there are many or large files. |
| **Desktop editor** | Shotcut, Kdenlive, GIMP, Krita, Audacity, CapCut | Agents can drive GIMP, Krita and Photoshop through MCP servers. For other editors they write scripts or equivalent FFmpeg commands. | Ask for step-by-step instructions. | Do fine timing and retouching by hand. |
| **Web service** | Runway, HeyGen, Midjourney, Canva, ElevenLabs, Suno, Claude, ChatGPT | Agents use a service through its API or MCP server when it has one, with your key or sign-in. | Use the website directly, with prompts written in chat. | Most have free tiers with limits or watermarks. |
| **Built-in image model** | GPT Image in ChatGPT, Nano Banana in Gemini | Coding agents call an image model through a skill or an MCP server. | ChatGPT makes and edits images directly in chat. Claude has no built-in image model: it draws SVG, HTML and charts, or uses image tools through MCP. | The Gemini app makes and edits images with its own model. |
| **Built-in video model** | Sora (OpenAI), Veo (Google) | Coding agents call a video model through a skill, an MCP server or an API key. | ChatGPT plans can include Sora for short clips. Claude has no built-in video model. | The Gemini app makes short clips with Veo on plans that include it. |

### Where to put a skill and how to call it

| Assistant | Where skill folders go | How to call a skill |
|---|---|---|
| **Claude Code** | `.claude/skills/` in your project, or `~/.claude/skills/` for all projects | Type `/skill-name`, or describe the task and Claude picks the skill |
| **Codex (CLI and app)** | `.agents/skills/` in your project, or `~/.agents/skills/` or `~/.codex/skills/` | Type `$skill-name`, or open the list with `/skills` |
| **Gemini CLI** | `.gemini/skills/` or `.agents/skills/` in your project | Check with `/skills list`, then describe the task |
| **Claude app (web, desktop)** | Upload the skill folder as a zip in Settings, Skills | Describe the task in chat |
| **ChatGPT** | Add the skill on the Skills page (plans that include Skills) | Describe the task in chat |

Skills use one open format, so the same folder works in Claude Code, Codex and Gemini CLI. The first time, tell the agent "Install this skill: [GitHub link]". Always read a skill’s files before installing it.

## 5. Video tools

| No. | Tool | Tool type | Description | Video create / read / edit | Domain | Paid or unpaid | Sample prompt |
|---:|---|---|---|---|---|---|---|
| 1 | [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Command-line tool | Cuts, crops, joins, converts and subtitles any video. | Read, Edit | General (all domains) | Free (open source) | "Crop reel.mp4 to 9:16, add music at -18 dB and burn in subtitles.srt." |
| 2 | [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Local app | Node-based studio that runs Wan, LTX, Hunyuan and other video models. | Create, Edit | General, Cartoons, Storytelling | Free (open source) | "Install ComfyUI with the Wan 2.2 image-to-video workflow and animate octopus.jpg." |
| 3 | [HyperFrames](https://github.com/heygen-com/hyperframes) | Agent skill | Composes HTML scenes into an MP4; also edits your own footage. | Create, Edit | Reels & Shorts, Motion graphics, Product demos | Free (open source) | "Build a 30-second Reel with animated titles from script.txt." |
| 4 | [Wan 2.2](https://github.com/Wan-Video/Wan2.2) | AI video model | Text and image to video, plus character animation and replacement. | Create, Edit | General, Astronomy & space, Storytelling | Free (open weights) | "Render a 5-second 9:16 clip of a spiral galaxy turning." |
| 5 | [HunyuanVideo 1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) | AI video model | Lightweight high-quality text and image to video. | Create | General, Astronomy & space | Free (open weights) | "Make a 5-second 720p clip of lava flowing at night." |
| 6 | [LTX-Video](https://github.com/Lightricks/LTX-Video) | AI video model | Fast text and image to video. | Create | General | Free (open source) | "Render a 5-second vertical clip from this prompt and show me the file." |
| 7 | [CogVideoX](https://github.com/THUDM/CogVideo) | AI video model | Text and image to video. | Create | General, Cartoons | Free (open source) | "Turn octopus.jpg into a 6-second clip with a slow push-in." |
| 8 | [Remotion Skills](https://github.com/remotion-dev/skills) | Agent skill | Teaches a coding agent to build React videos with Remotion. | Create | Motion graphics, Science explainer | Free for individuals and small teams | "Build a 1080×1920 React video from this brief." |
| 9 | [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | Local app | Topic in, short video out: script, voice, stock footage, captions. | Create | Reels & Shorts, News | Free (needs an LLM key) | "Make a 30-second Reel on black holes." |
| 10 | [Manim Skill](https://github.com/awesome-skills/manim-skill) | Agent skill | Math and science animations with Manim. | Create | Physics & math, Science explainer | Free (open source) | "Animate the Pythagorean proof as a 30-second scene." |
| 11 | [Anything2Explainer](https://github.com/Vincentwei1021/anything2explainer) | Agent skill | Any topic into a narrated explainer video. | Create | Science explainer | Free (open source) | "Make a narrated explainer on why the sky is blue." |
| 12 | [Stickman Video Director](https://github.com/doorlessai/stickman-video-director) | Agent skill | Scripts into animated stick-figure videos. | Create | Cartoons, Storytelling | Free (open source) | "Turn this script into a stickman video with captions and sound." |
| 13 | [SadTalker](https://github.com/OpenTalker/SadTalker) | AI video model | Photo plus audio into a talking head. | Create | AI presenters | Free (open source) | "Animate presenter.png speaking vo.mp3." |
| 14 | [LivePortrait](https://github.com/KwaiVGI/LivePortrait) | AI video model | Animates a portrait from a driving video; also edits portrait videos. | Create, Edit | AI presenters | Free (open source) | "Drive portrait.jpg with the expressions in driving.mp4." |
| 15 | [MuseTalk](https://github.com/TMElyralab/MuseTalk) | AI video model | Re-syncs lips in a recorded video to new audio. | Edit | AI presenters | Free (open source) | "Re-sync my lips in me.mp4 to vo_new.wav." |
| 16 | [WhisperX](https://github.com/m-bain/whisperX) | Command-line tool | Transcribes speech with word-level timestamps for captions. | Read | General (all domains) | Free (open source) | "Transcribe reel.mp4 and burn word-by-word captions with FFmpeg." |
| 17 | [auto-editor](https://github.com/WyattBlue/auto-editor) | Command-line tool | Cuts silences and dead air automatically. | Edit | General, Research talks | Free (open source) | "Cut the silences out of talk.mp4 with 0.2-second margins." |
| 18 | [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | Command-line tool | Finds scene cuts and splits a video into shots. | Read, Edit | Documentaries | Free (open source) | "Split documentary.mp4 into one file per scene." |
| 19 | [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | AI video model | Upscales video frames. | Edit | Astronomy & space, Clip enhancement | Free (open source) | "Upscale archive.mp4 by 4× and keep its audio." |
| 20 | [RIFE](https://github.com/hzwer/Practical-RIFE) | AI video model | Frame interpolation for smooth slow motion. | Edit | Clip enhancement | Free (open source) | "Make clip.mp4 into smooth 4× slow motion." |
| 21 | [ProPainter](https://github.com/sczhou/ProPainter) | AI video model | Removes objects and watermarks from video. | Edit | Clip enhancement | Free (open source) | "Remove the watermark in the bottom-right corner of clip.mp4." |
| 22 | [RobustVideoMatting](https://github.com/PeterL1n/RobustVideoMatting) | AI video model | Removes the background behind a person. | Edit | AI presenters | Free (open source) | "Remove the background from me.mp4 and put me over space.jpg." |
| 23 | [LosslessCut](https://github.com/mifi/lossless-cut) | Desktop editor | Fast trimming without re-encoding. | Edit | General | Free (open source) | "Trim 00:12 to 00:45 from talk.mp4 without re-encoding." |
| 24 | [Shotcut](https://github.com/mltframework/shotcut) | Desktop editor | Full timeline video editor. | Edit | General | Free (open source) | "Give me step-by-step Shotcut instructions to add a lower third." |
| 25 | [Kdenlive](https://github.com/KDE/kdenlive) | Desktop editor | Full timeline video editor. | Edit | General, Documentaries | Free (open source) | "Give me Kdenlive steps to color-grade and add subtitles." |
| 26 | [Short Video Maker](https://github.com/gyoridavid/short-video-maker) | MCP server | Makes short videos with captions and music through MCP or REST. | Create | Reels & Shorts | Free (open source) | "Make a 3-scene Reel with captions and music." |
| 27 | [ShortPulse](https://github.com/tylkokcr/ShortPulse) | Local app | Offline topic-to-vertical-video pipeline. | Create | Reels & Shorts, Science explainer | Free (open source) | "Make a vertical short on how vaccines train the body." |
| 28 | [Purffle Shorts](https://github.com/Chamanrajragu/purffle-shorts) | Local app | Faceless Shorts maker and podcast clipper, with MCP. | Create, Edit | Reels & Shorts | Free (needs an LLM key) | "Make a faceless Short on this topic." |
| 29 | [Paper2Video](https://github.com/SunandBean/paper2video) | Agent skill | arXiv paper into a narrated, fact-checked explainer. | Create | Research papers | Free (open source) | "Turn arXiv 1706.03762 into a narrated explainer with 3D scenes." |
| 30 | [Explainer Video](https://github.com/manoletre/explainer-video) | Agent skill | 3Blue1Brown-style explainers of papers. | Create | Science explainer, Research papers | Free (open source) | "Make a 60-second explainer of this paper." |
| 31 | [Notes to Video](https://github.com/cymcymcymcym/notes-to-video) | Agent skill | Notes into an animated explainer. | Create | Science explainer | Free (open source) | "Turn notes.md into an explainer with voiceover." |
| 32 | [Video Engine Skill](https://github.com/ninjasweb/video-engine-skill) | Agent skill | Animations timed word by word to a voiceover. | Create | Science explainer, Documentaries | Free (open source) | "Align my voiceover and animate the graphics to it." |
| 33 | [Video Production Skills](https://github.com/Jakeschincariol/video-production-skills) | Agent skill | 13 skills that turn a brief or footage into a rendered video. | Create, Edit | General | Free (open source) | "Use hyperframes to render a 45-second Reel from this brief." |
| 34 | [AI Clipping](https://github.com/social-media-skills/ai-clipping-skill) | Agent skill | Extracts short clips from long recordings. | Read, Edit | Reels & Shorts | Free (open source) | "Find the five best 30-second moments in podcast.mp4." |
| 35 | [AI Dubbing](https://github.com/social-media-skills/ai-dubbing-skill) | Agent skill | Translates and dubs existing video. | Edit | General | Free (open source) | "Dub reel.mp4 into Hindi and Nepali." |
| 36 | [Cross Post Video](https://github.com/social-media-skills/cross-post-video-skill) | Agent skill | Checks one video against each platform and exports versions. | Read, Edit | Reels & Shorts | Free (open source) | "Export TikTok, Reels and Shorts versions of reel.mp4." |
| 37 | [LocalVideo](https://github.com/tapsin/LocalVideo) | Local app | Prompt-to-video studio with Ollama planning and local Wan. | Create | Storytelling, Documentaries | Free (open source) | "Plan and render a 4-scene comet story." |
| 38 | [Story2Video](https://github.com/approximatelylinear/story2video) | Local app | Story into a storyboard and a clip per scene. | Create | Storytelling | Free (open source) | "Paste my story and generate a clip for each scene." |
| 39 | [Motion UI Videos](https://github.com/dauletbekalim/motion-ui-videos) | Agent skill | Product videos from your app’s repo. | Create | Product demos | Free (open source) | "Make a 15-second UI Reel of my app." |
| 40 | [Chanjing Avatar](https://github.com/chanjing-ai/Chanjing-Avatar) | AI video model | 720p audio-driven talking avatar (needs a large GPU). | Create | AI presenters | Free (open weights) | "Make a talking avatar from this photo and audio." |
| 41 | [Sora (in ChatGPT)](https://openai.com/sora) | Built-in video model | OpenAI’s text and image to video. | Create | General | Paid (ChatGPT plans) | "A 10-second vertical clip of a comet passing Earth, documentary style." |
| 42 | [Veo (in Gemini)](https://deepmind.google/models/veo/) | Built-in video model | Google’s video model with sound. | Create | General | Paid (Gemini plans) | "An 8-second clip of a scientist pointing at a hologram of DNA." |
| 43 | [Runway](https://runwayml.com) | Web service | Video generation and AI editing tools. | Create, Edit | General, Cartoons | Paid (free trial credits) | "Turn this still into a 10-second slow camera push." |
| 44 | [Kling AI](https://klingai.com) | Web service | Text and image to video. | Create | General | Paid (limited free credits) | "A 5-second clip of an astronaut floating past Saturn." |
| 45 | [HeyGen](https://www.heygen.com) | Web service | AI avatars and video translation. | Create, Edit | AI presenters | Paid (free tier) | "Make my avatar read script.txt in English and Hindi." |
| 46 | [CapCut](https://www.capcut.com) | Desktop editor | Popular Reels editor with auto captions and templates. | Edit | Reels & Shorts | Free (paid Pro) | "Give me CapCut steps for auto captions and a beat-synced cut." |
| 47 | [Descript](https://www.descript.com) | Web service | Edit video by editing its transcript. | Read, Edit | Documentaries, Research talks | Paid (free tier) | "Remove filler words and make a 60-second highlight." |
| 48 | [Opus Clip](https://www.opus.pro) | Web service | Turns long videos into short clips. | Read, Edit | Reels & Shorts | Paid (free tier) | "Clip my 40-minute talk into five Shorts." |

## 6. Image tools

| No. | Tool | Tool type | Description | Image create / read / edit | Domain | Paid or unpaid | Sample prompt |
|---:|---|---|---|---|---|---|---|
| 1 | [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Local app | Node-based studio for almost every image model. | Create, Edit | General | Free (open source) | "Install ComfyUI with a FLUX workflow and render my prompt." |
| 2 | [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | Local app | Classic browser UI for Stable Diffusion. | Create, Edit | General | Free (open source) | "Install it and load an SDXL model." |
| 3 | [Fooocus](https://github.com/lllyasviel/Fooocus) | Local app | Simple prompt-only image app. | Create | General | Free (open source) | "Install Fooocus and open it." |
| 4 | [InvokeAI](https://github.com/invoke-ai/InvokeAI) | Local app | Image app with a canvas for inpainting. | Create, Edit | General | Free (open source) | "Set up InvokeAI’s canvas for inpainting." |
| 5 | [FLUX](https://github.com/black-forest-labs/flux) | AI image model | High-quality text to image; Kontext edits by instruction. | Create, Edit | General, Reel covers | Free (schnell open; dev non-commercial) | "Make a 1080×1350 image of a neutron star, illustration style." |
| 6 | [Qwen-Image](https://github.com/QwenLM/Qwen-Image) | AI image model | Text to image with strong text rendering; Qwen-Image-Edit edits. | Create, Edit | Carousels & posters, Reel covers | Free (open source) | "Make a poster with the exact text "Why is the sky blue?"." |
| 7 | [HunyuanImage 2.1](https://github.com/Tencent-Hunyuan/HunyuanImage-2.1) | AI image model | 2K text to image. | Create | General, Astronomy & space | Free (open weights) | "A 2K image of the Milky Way over mountains." |
| 8 | [SD 3.5](https://github.com/Stability-AI/sd3.5) | AI image model | Stable Diffusion 3.5 models. | Create | General | Free (community license) | "Render four versions of this prompt." |
| 9 | [rembg](https://github.com/danielgatis/rembg) | Command-line tool | Removes image backgrounds. | Edit | Product & mockups, Presenter portraits | Free (open source) | "Remove the background from every photo in in/." |
| 10 | [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | AI image model | Upscales images. | Edit | Upscaling | Free (open source) | "Upscale every image in old/ by 4×." |
| 11 | [Upscayl](https://github.com/upscayl/upscayl) | Desktop editor | Desktop app for AI upscaling. | Edit | Upscaling | Free (open source) | "Upscale this folder with the default model." |
| 12 | [GFPGAN](https://github.com/TencentARC/GFPGAN) | AI image model | Restores faces. | Edit | Face retouch, Old photos | Free (open source) | "Restore the faces in family.jpg." |
| 13 | [CodeFormer](https://github.com/sczhou/CodeFormer) | AI image model | Restores blurry faces. | Edit | Face retouch | Free (open source) | "Fix the blurry face in selfie.jpg with fidelity 0.7." |
| 14 | [LaMa](https://github.com/advimman/lama) | AI image model | Removes objects and fills the gap. | Edit | Object removal | Free (open source) | "Remove the watermark from slide.png." |
| 15 | [SAM 2](https://github.com/facebookresearch/sam2) | AI image model | Segments any object from a click or box. | Read, Edit | Background removal, Science (counting) | Free (open source) | "Mask the telescope in photo.jpg." |
| 16 | [ControlNet](https://github.com/lllyasviel/ControlNet) | AI image model | Generates from a pose, edge or depth guide. | Create | Presenter portraits, Cartoons | Free (open source) | "Make the presenter match pose.png." |
| 17 | [IP-Adapter](https://github.com/tencent-ailab/IP-Adapter) | AI image model | Uses a reference image for style or subject. | Create | Cartoons, Restyle | Free (open source) | "Make five images in the style of style_ref.jpg." |
| 18 | [InstantID](https://github.com/instantX-research/InstantID) | AI image model | Keeps a face consistent from one photo. | Create | Presenter portraits | Free (open source) | "A presenter portrait in a lab coat that keeps face.jpg." |
| 19 | [PhotoMaker](https://github.com/TencentARC/PhotoMaker) | AI image model | Stylized portraits from a few photos. | Create | Presenter portraits | Free (open source) | "Four stylized portraits from these three photos." |
| 20 | [IC-Light](https://github.com/lllyasviel/IC-Light) | AI image model | Relights a subject. | Edit | Product & mockups | Free (open source) | "Relight product.png with warm window light from the left." |
| 21 | [OmniGen2](https://github.com/VectorSpaceLab/OmniGen2) | AI image model | Generates and edits from text and reference images. | Create, Edit | General | Free (open source) | "Put the person in me.jpg into a lab scene." |
| 22 | [Step1X-Edit](https://github.com/stepfun-ai/Step1X-Edit) | AI image model | Edits images by instruction. | Edit | Edit by instruction | Free (open source) | "Make the lab in lab.jpg look underwater." |
| 23 | [Kokon](https://github.com/GabrieleLozupone/kokon) | Local app | Edit photos by describing the change, on your GPU. | Edit | Edit by instruction | Free (open source) | "Change the sky in beach.jpg to a starry night." |
| 24 | [ai-toolkit](https://github.com/ostris/ai-toolkit) | Local app | Trains LoRAs for FLUX and other models. | Create | Custom style training | Free (open source) | "Train a LoRA on train/ with trigger word "mbpresenter"." |
| 25 | [Matplotlib](https://github.com/matplotlib/matplotlib) | Code library | Python plotting. | Create | Physics & math, Research figures | Free (open source) | "Plot the Planck curve for 3 temperatures, 1080×1350 PNG." |
| 26 | [Manim](https://github.com/ManimCommunity/manim) | Code library | Math animation library that also renders stills. | Create | Physics & math | Free (open source) | "Render a still of the unit circle with sin and cos labeled." |
| 27 | [Excalidraw](https://github.com/excalidraw/excalidraw) | Local app | Hand-drawn style diagram whiteboard. | Create, Edit | Science illustrations | Free (open source) | "Draw how GPS uses relativity." |
| 28 | [Excalidraw Diagram Skill](https://github.com/coleam00/excalidraw-diagram-skill) | Agent skill | Lets an agent draw Excalidraw diagrams. | Create | Science illustrations | Free (open source) | "Draw a hand-drawn diagram of the water cycle." |
| 29 | [draw.io](https://github.com/jgraph/drawio) | Desktop editor | Diagram editor. | Create, Edit | Science illustrations, Research figures | Free (open source) | "Write a draw.io file of a solar cell and export PNG." |
| 30 | [Mermaid](https://github.com/mermaid-js/mermaid) | Code library | Diagrams from text. | Create | Science illustrations | Free (open source) | "Draw the scientific method as a flowchart." |
| 31 | [ImageMagick](https://github.com/ImageMagick/ImageMagick) | Command-line tool | Batch resize, crop, convert and annotate. | Read, Edit | Batch export for Instagram | Free (open source) | "Resize photos/ to 1080×1350 and export JPG." |
| 32 | [Pillow](https://github.com/python-pillow/Pillow) | Code library | Python image editing. | Read, Edit | Batch export, Carousels | Free (open source) | "Add my logo to the corner of every image." |
| 33 | [Satori](https://github.com/vercel/satori) | Code library | Turns HTML and CSS into images. | Create | Carousels & posters | Free (open source) | "Build a 1080×1350 carousel slide from this template." |
| 34 | [GIMP](https://github.com/GNOME/gimp) | Desktop editor | Full photo editor. | Edit | General | Free (open source) | "Give me GIMP steps for a soft vignette." |
| 35 | [GIMP MCP](https://github.com/gimp-mcp/gimp-mcp) | MCP server | Lets an AI agent work inside GIMP. | Edit | General | Free (open source) | "Sharpen photo.jpg, add a vignette and export." |
| 36 | [Krita](https://github.com/KDE/krita) | Desktop editor | Painting and photo editor. | Create, Edit | Cartoons | Free (open source) | "Give me Krita steps to add a glow layer." |
| 37 | [darktable](https://github.com/darktable-org/darktable) | Desktop editor | RAW photo editor. | Edit | RAW photos | Free (open source) | "Run darktable-cli with my style on a folder." |
| 38 | [Stellarium](https://github.com/Stellarium/stellarium) | Desktop editor | Realistic sky renderer. | Create | Astronomy & space | Free (open source) | "Show tonight’s sky from Kathmandu and save a screenshot." |
| 39 | [GraXpert](https://github.com/Steffenhir/GraXpert) | Desktop editor | Removes gradients and noise from astrophotos. | Edit | Astronomy & space | Free (open source) | "Remove the gradient from m42.fits." |
| 40 | [Astropy](https://github.com/astropy/astropy) | Code library | Reads and processes astronomy FITS images. | Read, Edit | Astronomy & space | Free (open source) | "Open this FITS file and save a stretched PNG." |
| 41 | [canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design) | Agent skill | Anthropic’s skill for posters and visual art in code. | Create | Carousels & posters | Free (open source) | "Make a 1080×1350 poster for "Why the sky is blue"." |
| 42 | [SciPilot Figure](https://github.com/Haojae/scipilot-figure-skill) | Agent skill | Publication-grade scientific figures. | Create | Research figures | Free (open source) | "Turn data.csv into a two-panel figure readable on a phone." |
| 43 | [Schematic Figure](https://github.com/lgwrightlab/schematic-figure) | Agent skill | Scientific schematics as vector code. | Create | Science illustrations | Free (open source) | "Draw how a solar cell turns light into current." |
| 44 | [Threads Carousel Skill](https://github.com/itchernetski/threads-carousel-claude-skill) | Agent skill | Text posts into carousel images. | Create | Carousels & posters | Free (open source) | "Turn this post into a 7-slide carousel." |
| 45 | [Oil Cover](https://github.com/oil-oil/oil-cover) | Agent skill | Covers and thumbnails from your video frames. | Read, Create | Reel covers | Free (open source) | "Make a cover from the best frame of reel.mp4." |
| 46 | [ComfyUI MCP](https://github.com/Comfy-Org/comfy-mcp) | MCP server | Runs your local ComfyUI from AI agents. | Create, Edit | General | Free (open source) | "Render this prompt with FLUX, then upscale it." |
| 47 | [ChatGPT images](https://chatgpt.com) | Built-in image model | GPT Image inside ChatGPT. | Create, Edit | General, Reel covers | Free tier (paid for more) | "Make a Reel cover with the headline "Black holes in 60 s"." |
| 48 | [Gemini images (Nano Banana)](https://gemini.google.com) | Built-in image model | Google’s image model inside the Gemini app. | Create, Edit | General, Edit by instruction | Free tier (paid for more) | "Change the background of this photo to a night sky." |
| 49 | [Midjourney](https://www.midjourney.com) | Web service | Artistic image generation. | Create | General, Cartoons | Paid | "A cinematic illustration of a nebula, 4:5." |
| 50 | [Ideogram](https://ideogram.ai) | Web service | Image generation with accurate text. | Create | Carousels & posters | Paid (free tier) | "Poster with the text "Quantum tunnelling explained"." |
| 51 | [Canva](https://www.canva.com) | Web service | Design tool with templates and AI features. | Create, Edit | Carousels & posters | Free (paid Pro) | "Give me a Canva layout plan for a 7-slide carousel." |
| 52 | [Adobe Firefly](https://firefly.adobe.com) | Web service | Adobe’s image generation and editing. | Create, Edit | General | Paid (free credits) | "Generate a background of a clean lab bench." |
| 53 | [Adobe Photoshop](https://www.adobe.com/products/photoshop.html) | Desktop editor | Professional photo editor with generative fill. | Edit | General | Paid | "Remove the background and export a transparent PNG." |

## 7. Audio tools

| No. | Tool | Tool type | Description | Audio create / read / edit | Domain | Paid or unpaid | Sample prompt |
|---:|---|---|---|---|---|---|---|
| 1 | [Whisper](https://github.com/openai/whisper) | AI audio model | Speech to text in many languages. | Read | All domains (captions, transcripts) | Free (open source) | "Transcribe vo.wav into an SRT file." |
| 2 | [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | AI audio model | Faster Whisper transcription. | Read | All domains | Free (open source) | "Transcribe this folder of audio quickly on CPU." |
| 3 | [WhisperX](https://github.com/m-bain/whisperX) | AI audio model | Word-level timestamps and speaker labels. | Read | All domains (karaoke captions) | Free (open source) | "Make Timestamps.json with one entry per word from Voiceover.wav." |
| 4 | [Piper](https://github.com/OHF-Voice/piper1-gpl) | AI audio model | Fast local text to speech. | Create | All domains (voiceover) | Free (open source) | "Turn Script.txt into Voiceover.wav with a clear English voice." |
| 5 | [Kokoro](https://github.com/hexgrad/kokoro) | AI audio model | Small, natural-sounding text to speech. | Create | All domains (voiceover) | Free (open source) | "Read Script.txt with voice af_heart at speed 1.05." |
| 6 | [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx) | AI audio model | Kokoro on a lightweight CPU runtime. | Create | All domains (voiceover) | Free (open source) | "Generate the voiceover on CPU only." |
| 7 | [Chatterbox](https://github.com/resemble-ai/chatterbox) | AI audio model | Expressive text to speech with voice cloning. | Create | Storytelling, AI presenters | Free (open source) | "Read this line with more excitement, using my own voice sample." |
| 8 | [F5-TTS](https://github.com/SWivid/F5-TTS) | AI audio model | Voice cloning text to speech. | Create | AI presenters | Free (non-commercial weights) | "Clone my voice from sample.wav and read Script.txt." |
| 9 | [Dia](https://github.com/nari-labs/dia) | AI audio model | Two-speaker dialogue in one pass. | Create | Storytelling, Podcasts | Free (open source) | "Make a 30-second dialogue between a student and a professor." |
| 10 | [Higgs Audio](https://github.com/boson-ai/higgs-audio) | AI audio model | Expressive speech generation model. | Create | Storytelling | Free (check license) | "Narrate this story with a warm, slow voice." |
| 11 | [Demucs](https://github.com/facebookresearch/demucs) | AI audio model | Separates voice, drums, bass and other stems (archived, still works). | Edit | Documentaries, Podcasts | Free (open source) | "Separate the voice from the music in interview.mp3." |
| 12 | [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | AI audio model | Removes background noise from speech. | Edit | All domains (voice cleanup) | Free (open source) | "Clean the fan noise out of myvoice.wav." |
| 13 | [Resemble Enhance](https://github.com/resemble-ai/resemble-enhance) | AI audio model | Denoises and enhances speech. | Edit | All domains (voice cleanup) | Free (open source) | "Make myvoice.wav sound like a studio recording." |
| 14 | [pyannote-audio](https://github.com/pyannote/pyannote-audio) | AI audio model | Finds who spoke when. | Read | Podcasts, Interviews | Free (open source) | "Label the two speakers in podcast.wav." |
| 15 | [aeneas](https://github.com/readbeyond/aeneas) | Code library | Syncs a text script to its audio. | Read | All domains (subtitles) | Free (open source) | "Align Script.txt to Voiceover.wav and export SRT." |
| 16 | [MusicGen (AudioCraft)](https://github.com/facebookresearch/audiocraft) | AI audio model | Music and sound generation from text. | Create | Background music | Free (non-commercial weights) | "Make 30 seconds of calm lo-fi for a science Reel." |
| 17 | [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5) | AI audio model | Local music generation with lyrics. | Create | Background music, Songs | Free (open source) | "Make a 60-second upbeat track with no vocals." |
| 18 | [YuE](https://github.com/multimodal-art-projection/YuE) | AI audio model | Full songs with vocals from lyrics. | Create | Songs | Free (open source) | "Turn these lyrics about gravity into a pop song." |
| 19 | [Stable Audio Open](https://github.com/Stability-AI/stable-audio-tools) | AI audio model | Sound effects and short music loops. | Create | Sound effects | Free (community license) | "Make a 3-second whoosh for scene transitions." |
| 20 | [Audacity](https://github.com/audacity/audacity) | Desktop editor | Audio editor. | Edit | All domains | Free (open source) | "Give me Audacity steps to normalize and trim silence." |
| 21 | [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Command-line tool | Converts, trims, normalizes and mixes audio. | Read, Edit | All domains | Free (open source) | "Normalize vo.wav to -16 LUFS and mix music under it at -20 dB." |
| 22 | [ElevenLabs](https://elevenlabs.io) | Web service | Voices, dubbing, sound effects and music; hosted MCP server. | Create, Edit | All domains (voiceover) | Paid (free tier) | "Read Script.txt in a calm British voice and save MP3." |
| 23 | [ElevenLabs MCP](https://elevenlabs.io/docs/agents-platform/operate/hosted-mcp) | MCP server | Lets Claude, ChatGPT and agents call ElevenLabs. | Create, Edit | All domains (voiceover) | Paid (free tier) | "Use ElevenLabs to voice Script.txt and save Voiceover.mp3." |
| 24 | [Suno](https://suno.com) | Web service | Songs and music from a prompt. | Create | Background music, Songs | Paid (free tier) | "An upbeat instrumental for a 60-second physics Reel." |
| 25 | [OpenAI text to speech](https://platform.openai.com/docs/guides/text-to-speech) | Web service | Text to speech through the OpenAI API. | Create | All domains (voiceover) | Paid (API) | "Voice Script.txt with a friendly teacher tone." |
| 26 | [Adobe Podcast Enhance](https://podcast.adobe.com/enhance) | Web service | One-click speech cleanup. | Edit | All domains (voice cleanup) | Free (paid for more) | "Upload myvoice.wav and enhance it." |

## 8. Text tools

| No. | Tool | Tool type | Description | Text create / read / edit | Domain | Paid or unpaid | Sample prompt |
|---:|---|---|---|---|---|---|---|
| 1 | [Ollama](https://github.com/ollama/ollama) | Local LLM | Runs open language models on your computer. | Create, Read, Edit | General | Free (open source) | "Run qwen3 and draft three hooks for a Reel on black holes." |
| 2 | [Open WebUI](https://github.com/open-webui/open-webui) | Local app | Chat page for local and API models. | Create, Read, Edit | General | Free (open source) | "Install Open WebUI and connect it to my Ollama." |
| 3 | [Instagram Agent](https://github.com/Jakeschincariol/instagram-agent-skill) | Agent skill | /ig-reel, /ig-caption, /ig-carousel, /ig-human and more. | Create, Edit | Reels & Shorts | Free (open source) | "/ig-reel why gravity bends light, 45 seconds." |
| 4 | [YouTube Agent](https://github.com/Jakeschincariol/youtube-agent-skill) | Agent skill | /yt-script, /yt-chapters, /yt-seo and more. | Create, Read | Long videos & Shorts | Free (open source) | "/yt-script an 8-minute video on quantum tunnelling." |
| 5 | [TikTok Skills](https://github.com/sergebulaev/tiktok-skills) | Agent skill | Spoken hooks, short scripts and captions. | Create | Reels & Shorts | Free (open source) | "Write three 3-second hooks about solar flares." |
| 6 | [Instagram Skills](https://github.com/sergebulaev/instagram-skills) | Agent skill | Captions, carousel copy and Reel ideas. | Create | Reels & Shorts, Carousels | Free (open source) | "Write a caption for my Reel on DNA." |
| 7 | [Marker](https://github.com/datalab-to/marker) | Command-line tool | Converts PDFs, including papers, to Markdown. | Read | Research papers | Free (paid for large companies) | "Convert paper.pdf to Markdown with equations." |
| 8 | [arXiv MCP Server](https://github.com/blazickjp/arxiv-mcp-server) | MCP server | Searches and reads arXiv papers. | Read | Research papers | Free (open source) | "Find three recent papers on dark matter and summarize them." |
| 9 | [PaperQA](https://github.com/Future-House/paper-qa) | Code library | Answers questions from papers with citations. | Read | Research papers, Fact checking | Free (needs an LLM key) | "Check this script line against papers/ and cite the source." |
| 10 | [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | Code library | Reads text from images and PDFs. | Read | General | Free (open source) | "Extract the text from these slide screenshots." |
| 11 | [Tesseract](https://github.com/tesseract-ocr/tesseract) | Command-line tool | Classic OCR engine. | Read | General | Free (open source) | "OCR scan.png into text." |
| 12 | [LanguageTool](https://github.com/languagetool-org/languagetool) | Local app | Grammar and style checker for 25+ languages. | Edit | General | Free (paid Premium) | "Check Script.txt for grammar mistakes." |
| 13 | [Vale](https://github.com/errata-ai/vale) | Command-line tool | Checks writing against a style guide. | Edit | General | Free (open source) | "Flag passive voice and jargon in Script.txt." |
| 14 | [Pandoc](https://github.com/jgm/pandoc) | Command-line tool | Converts between Markdown, Word, PDF and more. | Edit | General | Free (open source) | "Convert notes.md to a Word file." |
| 15 | [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) | Desktop editor | Creates, syncs and translates subtitles. | Create, Edit | All domains (captions) | Free (open source) | "Give me steps to shift all subtitles by 0.3 seconds." |
| 16 | [Argos Translate](https://github.com/argosopentech/argos-translate) | Code library | Offline translation. | Edit | General | Free (open source) | "Translate captions.srt into Hindi offline." |
| 17 | [LibreTranslate](https://github.com/LibreTranslate/LibreTranslate) | Local app | Self-hosted translation API. | Edit | General | Free (open source) | "Run LibreTranslate and translate my caption into Nepali." |
| 18 | [Claude](https://claude.ai) | Web service | Anthropic’s assistant: research, scripts, fact checks. | Create, Read, Edit | General | Free tier (paid for more) | "Write a 45-second science Reel script with sources." |
| 19 | [ChatGPT](https://chatgpt.com) | Web service | OpenAI’s assistant. | Create, Read, Edit | General | Free tier (paid for more) | "Give me five hooks for a Reel on time dilation." |
| 20 | [Gemini](https://gemini.google.com) | Web service | Google’s assistant; can also read uploaded video. | Create, Read, Edit | General | Free tier (paid for more) | "Watch reel.mp4 and suggest where viewers may drop off." |
| 21 | [NotebookLM](https://notebooklm.google.com) | Web service | Summaries and audio overviews from your own sources. | Read, Create | Research papers | Free (paid for more) | "Summarize these three papers in plain words." |
| 22 | [Perplexity](https://www.perplexity.ai) | Web service | Answers with cited web sources. | Read | Fact checking, News | Free (paid Pro) | "Is it true that light slows down in water? Cite sources." |
| 23 | [Grammarly](https://www.grammarly.com) | Web service | Grammar and tone checker. | Edit | General | Free (paid Pro) | "Check my caption for tone and grammar." |

## 9. Composition tools

| No. | Tool | Tool type | Description | Composition of video, image, audio, text | Domain | Paid or unpaid | Sample prompt |
|---:|---|---|---|---|---|---|---|
| 1 | [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Command-line tool | Joins clips, images, voice, music and subtitles into one file. | Video, image, audio, text | General (all domains) | Free (open source) | "Combine scene_*.mp4, Voiceover.wav, music.mp3 and captions.srt into Final.mp4." |
| 2 | [HyperFrames](https://github.com/heygen-com/hyperframes) | Agent skill | HTML scenes with narration, titles and footage into one MP4. | Video, image, audio, text | Reels & Shorts, Motion graphics | Free (open source) | "Compose Presenter.mp4 below the science visuals with captions." |
| 3 | [Remotion](https://github.com/remotion-dev/remotion) | Code library | Videos built in React, with audio, images and captions. | Video, image, audio, text | Motion graphics, Science explainer | Free for individuals and small teams | "Build a Remotion composition from Script.txt and Timestamps.json." |
| 4 | [MoviePy](https://github.com/Zulko/moviepy) | Code library | Python video editing and compositing. | Video, image, audio, text | General | Free (open source) | "Write a MoviePy script that stacks two clips and adds captions." |
| 5 | [Motion Canvas](https://github.com/motion-canvas/motion-canvas) | Code library | Code-driven animations synced to voiceover. | Video, image, audio, text | Science explainer, Motion graphics | Free (open source) | "Animate this diagram in sync with Voiceover.wav." |
| 6 | [Revideo](https://github.com/midrender/revideo) | Code library | Create videos with code (Motion Canvas based). | Video, image, audio, text | Reels & Shorts | Free (open source) | "Render a template Reel with my text and music." |
| 7 | [Editly](https://github.com/mifi/editly) | Command-line tool | Declarative video editing from a JSON spec. | Video, image, audio, text | Reels & Shorts | Free (open source) | "Write an editly spec that turns these images into a slideshow with music." |
| 8 | [Manim](https://github.com/ManimCommunity/manim) | Code library | Math animations with text, images and sound. | Video, image, audio, text | Physics & math | Free (open source) | "Add Voiceover.wav to my Manim scene and render it." |
| 9 | [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | Local app | Script, voice, stock clips, music and captions in one pipeline. | Video, audio, text | Reels & Shorts, News | Free (needs an LLM key) | "Make a 30-second Reel on black holes." |
| 10 | [ShortPulse](https://github.com/tylkokcr/ShortPulse) | Local app | Offline pipeline: script, voice, visuals, captions. | Video, image, audio, text | Reels & Shorts | Free (open source) | "Make a vertical short on how vaccines work." |
| 11 | [Short Video Maker](https://github.com/gyoridavid/short-video-maker) | MCP server | Combines clips, voice, captions and music through MCP. | Video, audio, text | Reels & Shorts | Free (open source) | "Make a 3-scene Reel with captions and music." |
| 12 | [Video Production Skills](https://github.com/Jakeschincariol/video-production-skills) | Agent skill | Brief or footage into a rendered video with audio. | Video, image, audio, text | General | Free (open source) | "Render a 45-second Reel from this brief and my voiceover." |
| 13 | [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Local app | Chains image, video and audio models in one graph. | Video, image, audio | General | Free (open source) | "Build a workflow: image, then video, then upscale." |
| 14 | [Kdenlive](https://github.com/KDE/kdenlive) | Desktop editor | Timeline editor for video, audio, titles. | Video, image, audio, text | General, Documentaries | Free (open source) | "Give me Kdenlive steps to place the presenter below the visual." |
| 15 | [Shotcut](https://github.com/mltframework/shotcut) | Desktop editor | Timeline editor. | Video, image, audio, text | General | Free (open source) | "Give me Shotcut steps for picture-in-picture." |
| 16 | [OpenShot](https://github.com/OpenShot/openshot-qt) | Desktop editor | Simple timeline editor. | Video, image, audio, text | General | Free (open source) | "Give me OpenShot steps to add titles and music." |
| 17 | [Blender](https://github.com/blender/blender) | Desktop editor | 3D plus a video sequence editor. | Video, image, audio, text | Astronomy & space, Motion graphics | Free (open source) | "Write a Blender Python script that renders a rotating planet with a title." |
| 18 | [CapCut](https://www.capcut.com) | Desktop editor | Popular Reels editor with templates and auto captions. | Video, image, audio, text | Reels & Shorts | Free (paid Pro) | "Give me CapCut steps to add auto captions and a beat-synced cut." |
| 19 | [Canva](https://www.canva.com) | Web service | Templates for video, images, music and text. | Video, image, audio, text | Reels & Shorts, Carousels | Free (paid Pro) | "Give me a Canva plan for a 30-second Reel template." |
| 20 | [Descript](https://www.descript.com) | Web service | Edit video, audio and captions through the transcript. | Video, audio, text | Podcasts, Documentaries | Paid (free tier) | "Remove filler words and add captions." |
| 21 | [Adobe Premiere Pro](https://www.adobe.com/products/premiere.html) | Desktop editor | Professional timeline editor. | Video, image, audio, text | General | Paid | "Give me Premiere steps for auto-captioning and color matching." |

---

Links checked December 2026. Prices and plans change often; check each site before you rely on a free tier.
