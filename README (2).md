# Awesome Agentic Video Creation

A practical guide to making educational Reels, Shorts, and TikToks. Follow one linked-list example from a source-backed script to a vertical video, choose from 171 directory entries, or give the production brief to an AI agent.

[Quick Start](#quick-start) · [Storyboard](#storyboard-and-editing-table) · [Tool directory](#tool-directory) · [Example agent brief](#end-to-end-example)

### Contents

| Section | What you’ll find |
| --- | --- |
| [1. Video creation workflow](#1-video-creation-workflow) | [Pre-production](#pre-production) · [Production](#production) · [Post-production](#post-production) · [Publishing](#publishing) · [Analysis and optimization](#analysis-and-optimization) |
| [2. Tools](#2-tools) | [What is a tool?](#what-is-a-tool) · [Tool types](#tool-types) · [Video](#video-tools) · [Image](#image-tools) · [Audio](#audio-tools) · [Text](#text-tools) · [Composition](#composition-tools) |
| [3. Agents](#3-agents) | [Architecture](#agent-architecture) · [Access](#tool-access) · [Selection](#tool-selection) · [Orchestration](#agent-orchestration) · [Evaluation](#evaluation-and-feedback) · [Setup](#assistant-specific-setup) · [Example](#end-to-end-example) |

```mermaid
flowchart TD
    A[Brief and sources] --> B[Agent plans scenes]
    B --> C{Choose a tool}
    C --> D[Voice and captions]
    C --> E[Graphics and motion]
    D --> F[Review scene]
    E --> F
    F -->|Revise one clip| C
    F -->|All clips approved| G[Assemble and review]
    G -->|Authorized| H[Publish]
    H --> I[Measure retention]
    I -->|Next brief| B
```

### Quick Start

Create a **nine-second silent preview** of the three storyboard beats. In a new folder, run this in Bash with [FFmpeg](https://ffmpeg.org/download.html) installed. The build needs `drawtext`, a default font, and `libx264`. No API key or model download is needed.

```bash
ffmpeg -hide_banner -loglevel error -n \
  -f lavfi -i "color=c=0x101C2C:s=1080x1920:r=30:d=9" \
  -vf "drawtext=text='LINKED LISTS':fontsize=42:fontcolor=0x58E6C0:x=(w-tw)/2:y=600,
       drawtext=text='Insert C between A and B':fontsize=62:fontcolor=white:x=(w-tw)/2:y=880:enable='lt(t,3)',
       drawtext=text='1. Set C.next = B':fontsize=72:fontcolor=white:x=(w-tw)/2:y=880:enable='gte(t,3)',
       drawtext=text='2. Set A.next = C':fontsize=72:fontcolor=0x58E6C0:x=(w-tw)/2:y=1020:enable='gte(t,6)'" \
  -c:v libx264 -pix_fmt yuv420p -movflags +faststart preview.mp4

ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration \
  -of default=noprint_wrappers=1 preview.mp4
```

Expect **1080 × 1920**, **270 frames**, and **9 seconds**. At 3 seconds the first pointer assignment appears. At 6 seconds the second appears beneath it. The command preserves any existing `preview.mp4`. Choose a new filename for another take.

To turn the preview into a narrated animation, follow the [storyboard](#storyboard-and-editing-table) or copy the [agent brief](#end-to-end-example). The examples below describe files you create during production.

## 1. Video creation workflow

Start with [text tools](#text-tools) for the script. Use [audio tools](#audio-tools) to time the narration before creating [images](#image-tools) and [video clips](#video-tools). Choose a [composition tool](#composition-tools) to assemble the final cut.

### Pre-production

- [ ] Choose a topic and write down the one idea viewers should remember.
- [ ] Research the topic, verify key claims, and save the sources.
- [ ] Define the audience and what they already know.
- [ ] Write a hook for the first 1–3 seconds.
- [ ] Draft the narration and a closing line that answers the opening question.
- [ ] Divide the script into scenes. Give each scene an ID and pair its narration with a visual action.
- [ ] Fill in the [storyboard and editing table](#storyboard-and-editing-table) with estimated times, narration, and visual actions.
- [ ] Choose a visual style that makes the idea easy to follow.
- [ ] List the assets each scene needs.

### Production

- [ ] Record or generate the voiceover. Update the storyboard timings to match the narration.
- [ ] Write instructions for each scene. Specify what moves, when it moves, and what the final frame should show.
- [ ] Prepare the images, diagrams, characters, and backgrounds.
- [ ] Film, animate, or generate each scene separately.
- [ ] Record a presenter or generate a talking avatar if needed.
- [ ] Review each clip against the script for accuracy and visual clarity.
- [ ] For any scene that needs work, revise the prompt or switch tools and regenerate only that clip.

Keep the narration, instructions, and rendered clip together under each scene ID so you can revise one scene without losing the others.

### Post-production

#### Storyboard and editing table

On a phone, scroll the table horizontally to see the audio, editing, and output columns. Start with one row per planned clip. As you produce each clip, add the asset filenames and audio cues. During editing, update the timing, transitions, and output filenames.

**ID** gives the playback order. Keep **scene_id** tied to the original storyboard scene even if you move a clip or split it into multiple shots.

In **Claim resources**, link to the page, figure, or timestamp that supports the narration or visual. For a question, cite the source that explains the answer.

| ID | Time (start–end) | Duration | Narration / Script | Claim resources | Scene description | Visual assets | Audio / Voiceover | Music | Sound effects | On-screen text | Subtitles | Transition / Edit | Output clip | scene_id |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 00:00–00:03 | 3 s | How do you insert a node between A and B? | [CMU, slide 42 · Insertion diagram](https://www.cs.cmu.edu/~mrmiller/15-121/Slides/12-SinglyLinkedList.pdf#page=38) | Show A → B. Slide C into the space above the arrow. | `nodes.svg`, `ab.svg` | `01.wav` | Fade in `bed.mp3` | Play `pop.wav` as C appears | Insert C | `01.srt` | Open on A → B. Hold all three nodes in place. | `01.mp4` | `01` |
| 2 | 00:03–00:06 | 3 s | First, make C point to B. | [CMU, slide 42 · Step 1](https://www.cs.cmu.edu/~mrmiller/15-121/Slides/12-SinglyLinkedList.pdf#page=38) | Draw C → B on “point to B.” Keep A → B visible. | `nodes.svg`, `ab.svg`, `cb.svg` | `02.wav` | Keep `bed.mp3` low | Play `click.wav` when the arrow reaches B | `C.next = B` | `02.srt` | Match the previous frame. Highlight C → B. | `02.mp4` | `02` |
| 3 | 00:06–00:09 | 3 s | Now change A’s pointer to C. | [CMU, slide 42 · Step 2](https://www.cs.cmu.edu/~mrmiller/15-121/Slides/12-SinglyLinkedList.pdf#page=38) | Redirect A → B to A → C. Highlight the full path A → C → B. | `nodes.svg`, `ab.svg`, `ac.svg`, `cb.svg` | `03.wav` | Fade out `bed.mp3` | Play `click.wav` when the arrow reaches C | `A.next = C` | `03.srt` | Hold the final path for the last second. | `03.mp4` | `03` |

**Total duration** is 9 seconds. The filenames and timings are examples. Use the recorded narration to set the final cut points. Offset each clip’s subtitles by its start time when combining them into one track.

#### Scene evaluation and regeneration

Review each clip at normal speed and pause on the key frame. In scene 02, both A and C must point to B. If A already points to C, the animation has skipped a step.

| Problem | First fix | What to check again |
| --- | --- | --- |
| A claim lacks support | Check the source and rewrite the line | Narration, captions, and visual agree with the reference |
| An arrow points to the wrong node | Correct the animation instructions or draw the arrows in code | First and last frames match adjacent clips |
| A voice line runs long | Extend the hold or shorten the line | Recalculate later start times and subtitle offsets |
| The renderer fails twice | Save the error and try a compatible alternative | Match aspect ratio, frame rate, colors, and fonts |

Keep the last approved clip until its replacement passes review. For a visual-only revision, reuse the voiceover and captions. Reassemble the export and check both cuts around the replacement.

#### Editing and export checklist

- [ ] Assemble the clips in order and trim unnecessary pauses.
- [ ] Synchronize each visual action with the corresponding words in the narration.
- [ ] Add transitions or effects where they help viewers follow a change.
- [ ] Set background music low enough to hear the narration clearly.
- [ ] Time sound effects to key actions.
- [ ] Reduce distracting noise and balance audio levels across clips.
- [ ] Add subtitles and check spelling, timing, and readability on a phone.
- [ ] Match colors and brightness across scenes.
- [ ] Apply consistent branding without covering important visuals.
- [ ] Watch the full video for factual errors, missing frames, and audio drift.
- [ ] Export a vertical MP4 at 1080 × 1920 (9:16) and play back the exported file.

### Publishing

- [ ] Choose a cover frame or create a thumbnail that shows the main idea.
- [ ] Write a title and caption that tell viewers what they will learn.
- [ ] Select relevant keywords and hashtags for each platform.
- [ ] Check usage rights for footage, music, and images. Add any required credits and AI disclosures.
- [ ] Preview the post on each platform, check that interface controls do not cover subtitles, then schedule or publish it.

### Analysis and optimization

- [ ] Record views, comments, shares, and saves where available. Compare posts at the same age, such as 48 hours after publication.
- [ ] Review the audience retention graph and match drop-offs or replays to scene IDs.
- [ ] Compare hooks and scenes across similar videos to identify patterns.
- [ ] Choose one change to test in the next storyboard and decide how to measure it.

For example, if viewers leave during the pointer change in scene 03, try holding the final A → C → B diagram for one extra second. Compare retention through that step in the next version.

## 2. Tools

### What is a tool?

A **tool** is a function, program, AI model, or service that accepts input, performs a task, and returns a result. For example, a text-to-speech model takes a script and a voice selection as input and returns an audio file.

#### Input, processing, output and CRUD

When a tool works with project files or records, its actions can include one or more **CRUD** operations.

| Operation | Input | Action | Result |
| --- | --- | --- | --- |
| Create | Script for scene 02 and a voice selection | Generate narration | A new audio file, `02.wav` |
| Read | `02.wav` | Measure its duration | A duration in seconds |
| Update | Scene 02 and the measured duration | Revise the storyboard timing | An updated scene row |
| Delete | An obsolete preview selected for removal | Remove that preview | A confirmation or error |

**Composition** combines clips, audio, and subtitles into a finished video. A composition tool can read several files and create a single MP4.

The directory lists free and open-source options alongside paid services. Check hardware requirements, API costs, and commercial-use terms before choosing a tool.

### Tool types

Classify a tool by **what it is**. Then describe [how the agent accesses it](#tool-access) and [how the agent coordinates the work](#agent-orchestration). These categories are a practical guide for this repository. They apply across assistants and can overlap.

| Tool type | What it does | Examples |
| --- | --- | --- |
| AI model | Uses learned patterns to generate or interpret media | Whisper, Kokoro, FLUX |
| Function | Performs a specific operation on supplied inputs | A Python function that adds clip durations |
| Library or framework | Provides reusable code for building a scene or processing media | Manim, Remotion |
| Command-line tool | Runs a command with arguments | FFmpeg, ImageMagick |
| Desktop application | Provides an installed editing workspace | Blender, Kdenlive |
| Web application | Provides an interface in a browser | ComfyUI, Canva |
| Web service | Accepts requests and returns results over a network | ElevenLabs, Runway |

The directories below also list skills and MCP servers. The **Resource type** column identifies what each link provides. A skill supplies instructions for a task. An MCP server exposes tools an agent can call.

### Tool directory

Choose a starting point based on what the viewer needs to see. Each expandable table includes sample prompts. A tool can appear in several categories, so **171 entries** includes repeat appearances.

| Goal | Suggested starting tools | First check |
| --- | --- | --- |
| Make a local draft on a laptop | Recorded voice, FFmpeg, and a subtitle file | Test a short clip before rendering at full resolution |
| Explain an algorithm precisely | Manim for geometry, Remotion for layout, FFmpeg for export | Step through each state change |
| Produce a narrated Reel | Kokoro for speech, Whisper for a transcript, FFmpeg for assembly | Check pronunciation and subtitle timing |
| Mix local work with hosted generation | Local script and editing tools plus a hosted visual service | Check upload permissions, generation cost, and usage rights |

The cost labels are starting points. Before committing to a tool, check its current plan, model license, hardware requirements, and any restrictions on exported media.

### Video tools

<details>
<summary>Browse 48 entries and sample prompts</summary>

| No. | Tool | Resource type | Description | Video create / read / edit | Domain | Cost | Sample prompt |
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

</details>

### Image tools

<details>
<summary>Browse 53 entries and sample prompts</summary>

| No. | Tool | Resource type | Description | Image create / read / edit | Domain | Cost | Sample prompt |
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

</details>

### Audio tools

<details>
<summary>Browse 26 entries and sample prompts</summary>

| No. | Tool | Resource type | Description | Audio create / read / edit | Domain | Cost | Sample prompt |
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

</details>

### Text tools

<details>
<summary>Browse 23 entries and sample prompts</summary>

| No. | Tool | Resource type | Description | Text create / read / edit | Domain | Cost | Sample prompt |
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

</details>

### Composition tools

<details>
<summary>Browse 21 entries and sample prompts</summary>

| No. | Tool | Resource type | Description | Composition of video, image, audio, text | Domain | Cost | Sample prompt |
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

</details>

## 3. Agents

### Agent architecture

An **AI agent** coordinates tools to complete a [video creation workflow](#1-video-creation-workflow). It breaks a request into tasks, passes each result to the next tool, and checks whether the output meets your requirements.

The **planner** breaks the brief into scenes. The **executor** calls tools with the required inputs. The **reviewer** compares the results with the storyboard. One agent can perform all three roles, with a human reviewing claims and approving publication.

### Tool access

An access mechanism describes **how the agent reaches a tool**. A single task can use several mechanisms. For example, an agent can run Python code that calls a speech service through its SDK.

| Access mechanism | How it works | Example |
| --- | --- | --- |
| Native tool calling | Invoke a capability built into the assistant | Generate a cover image with a built-in image tool |
| Function calling | Send structured arguments to a registered function | Call `get_duration(file="02.wav")` |
| Model Context Protocol (MCP) | Discover and call tools exposed by a connected server | Submit a render through a ComfyUI MCP server |
| REST API | Send an HTTP request to a service endpoint | Send narration text to a speech synthesis endpoint |
| Software development kit (SDK) | Call a provider’s client library | Generate a voiceover with the ElevenLabs Python SDK |
| Shell or CLI | Run a command with arguments | Use FFmpeg to combine a clip and its narration |
| Code execution | Run a script that uses a library or framework | Render a linked-list animation with Manim |
| Browser automation | Operate a web interface | Fill in a draft caption in a publishing dashboard |
| Computer use | Interact with a desktop interface through mouse and keyboard actions | Adjust a clip on an editor’s timeline |

**Can an agent use every tool you name?** It needs an available interface, permission to use it, and access to the files and computing resources. If a cloud session cannot reach your local renderer, have it prepare the script and render instructions for the machine that can.

### Tool selection

**Do I have to name the tool?** Usually you can specify the result. Name a tool when a voice, file format, or rendering method matters.

An agent matches your request to available tool descriptions, checks the required inputs, and uses the result of one step to plan the next. It may discover tools through built-in functions, connected Model Context Protocol (MCP) servers, or instructions in a skill. With access to a shell or API, it can also run programs and models directly.

| Situation | Do you need to name the tool? |
|---|---|
| One skill or MCP tool clearly matches your request | No. "Make a 45-second Reel script about black holes" is enough when /ig-reel is installed. |
| Several installed tools could do the job (Kokoro, Piper and ElevenLabs all make voiceovers) | Yes, name the one you want, or the agent picks for you. |
| The tool is a command-line tool, library or model with no skill | Optional. Say “Use WhisperX for the timestamps” if you want that specific tool. |
| You always want the same choice | Write it once in `CLAUDE.md` (Claude Code), `AGENTS.md` (Codex) or `GEMINI.md` (Gemini CLI), for example "For voiceover always use Kokoro, voice af_heart". |

For scene 02, prefer a renderer that can keep A → B visible while drawing C → B. If two tools meet that requirement, compare a short preview from each using the same timing and resolution. Choose the one that preserves the arrows and fits the available budget.

### Agent orchestration

Orchestration describes **how the agent coordinates tasks** and decides what to do with each result.

| Mechanism | Purpose | Reel example |
| --- | --- | --- |
| Skills | Package reusable instructions and optional scripts | Apply the same subtitle style to every clip |
| Prompt templates | Specify consistent inputs and expected outputs | Request narration, a visual action, and a source for each scene |
| Workflow orchestration | Order tasks and pass results between tools | Measure the voiceover before setting animation timing |
| Subagents | Delegate independent work when supported | Assign a separate reviewer to check the scientific claims |
| Memory | Retain decisions and project state | Keep the chosen voice and approved scene IDs in a project file |
| Evaluation | Check outputs and decide what needs revision | Compare the audio and video durations and flag mismatched clips |

**FFmpeg example.** FFmpeg is the command-line tool. The agent accesses it through a shell. A reusable export skill can tell the agent to assemble the clips in playback order, check the result with `ffprobe`, and flag any timing mismatch before delivery.

### Evaluation and feedback

Keep one record per clip version. A simple review loop is to render a draft, run the technical checks, then review the claim and the visual together. If the draft fails, record the reason before changing the prompt or renderer.

<details>
<summary>Example scene record in JSON</summary>

```json
{
  "scene_id": "02",
  "order": 2,
  "version": 1,
  "start_seconds": 3,
  "duration_seconds": 3,
  "narration": "First, make C point to B.",
  "claim_resources": [
    "https://www.cs.cmu.edu/~mrmiller/15-121/Slides/12-SinglyLinkedList.pdf#page=38"
  ],
  "generation_prompt": "Keep A pointing to B. Draw C pointing to B on the words 'point to B'.",
  "assets": ["nodes.svg", "ab.svg", "cb.svg"],
  "voiceover": "02.wav",
  "subtitles": "02.srt",
  "tool_name": "Manim",
  "model_name": null,
  "model_version": null,
  "seed": null,
  "generation_cost_usd": null,
  "generation_time_seconds": null,
  "quality_score": null,
  "retry_count": 0,
  "status": "planned",
  "output_path": "scenes/02/v1/02.mp4"
}
```

Save this example as `scenes/02/v1/scene.json`. Resolve asset filenames relative to that folder and the output path relative to the project root. Use `null` for unknown or inapplicable values. For a new attempt, copy the record to `v2`, update the version and output path, and increment the retry count.

</details>

Use `planned`, `rendered`, `needs_revision`, and `approved` to track progress. An optional score can count four checks worth one point each — factual support, correct visual state, timing, and readability. Record the failed checks so the next attempt has a specific goal.

### Assistant-specific setup

Start by checking what the assistant can access in the current session. A local checkout, a hosted workspace, and a chat with uploaded files can expose different tools.

| Assistant | Suggested starting point | Test before rendering |
| --- | --- | --- |
| Claude Code | Put the project brief in `CLAUDE.md` | Ask it to locate the scene assets and describe its render command |
| Codex | Put project instructions in `AGENTS.md` | Check that the selected environment has FFmpeg and the required fonts |
| Gemini CLI | Document preferences in `GEMINI.md` | Ask which tools can read the storyboard and write the preview |
| Claude or ChatGPT | Provide the brief, source material, and authorized files | Check whether the session can render the clip or provide a script for local use |

For a reusable skill, describe the task, expected inputs, output files, and review criteria. Review its scripts and dependencies before installation. If the assistant cannot find it, confirm the skill is enabled in that environment and that its description matches the request.

### End-to-end example

Copy this brief into an agent with access to the project folder.

> Make a nine-second, 1080 × 1920 educational Reel at 30 fps. Use the three scenes in the [storyboard](#storyboard-and-editing-table) and verify the pointer order against the linked lecture. Keep each scene editable. Use local tools and existing assets first. If a required tool or file is missing, identify it and propose a substitute before using a paid service.
>
> Save each clip and its review record in a versioned scene folder. Keep A → B visible while drawing C → B in scene 02. Only redirect A → C in scene 03. End on A → C → B. Assemble the clips, check narration and subtitles, and return a draft MP4 with a short review report. Stop before publishing.

| Stage | What the agent does | Result |
| --- | --- | --- |
| Pre-production | Check the insertion order against the source and fill in the [storyboard](#storyboard-and-editing-table). | Three scenes with narration and references |
| Production | Generate the voiceover, measure each clip, and animate the arrows to match the speech. | Separate audio and video files for each scene |
| Post-production | Assemble the clips, add subtitles, and check the duration and final A → C → B path. If one arrow is wrong, revise that scene and reassemble the video. | A vertical MP4 for review |
| Publishing | Prepare the cover and caption. Publish only if authorized and connected to the account. | A draft or published post |
| Analysis and optimization | When retention data is available, match viewer drop-offs to scene timings and suggest one change to test. | A revision plan for the next Reel |

**Revision example**

> Regenerate only scene 02 using the same narration and timing. Keep the original clip, save the replacement as version 2, and compare it with the last frame of scene 01 and the first frame of scene 03. Rebuild the draft after the replacement passes review.

---

**References** · [CMU linked-list lecture, slide 42](https://www.cs.cmu.edu/~mrmiller/15-121/Slides/12-SinglyLinkedList.pdf#page=38) · [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) · [FFprobe](https://ffmpeg.org/ffprobe.html) · [Manim](https://docs.manim.community/) · [Remotion](https://www.remotion.dev/docs/)

**Contributors** · To propose a tool or correction, include its official link, a reproducible example, the environment you used, and the date you checked pricing or availability. For workflow changes, explain which step improves and how to test it.

**License** · No license is specified for this guide. Each linked project, model, and media asset has its own terms.

[Back to contents](#contents)
