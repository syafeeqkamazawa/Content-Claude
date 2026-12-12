# Content-Claude — video editing preferences

Owner's standing instructions for every video edited in this repo (HyperFrames
projects live under `videos/<project>/`). Follow them unless the owner says
otherwise for a specific video.

## Overlays

- Visual overlays are **full-screen** cutaways (cover the whole 1080×1920
  frame) — not small cards or stickers beside the speaker.
- **Realistic visuals only.** No emoji, cartoon stickers or symbol icons.
- **Every person shown must fully cover aurat** (menutup aurat sempurna):
  - men: loose clothing from navel to below the knee at minimum — use long
    trousers to the ankle; no shorts, no bare torso;
  - women: hijab covering hair, neck and chest, loose clothing covering the
    whole body except face and hands.
  Check every generated or stock image for this before using it; regenerate
  anything that fails.
- **Overlays move** (owner, 16 Oct): AI photos are split into a cut-out
  subject and a background plate (`tools/plx.sh`, HyperFrames
  remove-background) and the two layers drift apart (2.5D parallax); photos
  with no subject get a camera pan. Real B-roll footage stays as video.
- AI-generated photos carry a small "ILUSTRASI AI" tag, and the owner should
  switch on TikTok's "AI-generated content" label when posting.

## Hero Hige (owner, 17 Oct — this product only)

- **No captions / subtitles.**
- Overlays are **only the key points**, as stylish moving text (zoom in / zoom
  out, slides, punches) — no AI photos.
- The clip of the owner using the product goes in the middle as a
  **fast-forward, full-screen overlay**.

## Captions

- **Caption position = the owner's 11 Nov screenshot (overrides the 9 Nov line below):** "Guna caption
  style sama seperti dalam gambar. Kedudukan caption iaitu jarak caption dengan beg kuning pun mesti sama
  seperti dalam gambar" (reference `docs/caption-position-11nov.jpg`): the 6 Nov Rubik Mono One word
  caption at `word: {"size": 62, "top": 1328}` — cap height ~50 px, centred at ~1423 px (74 % of 1920),
  ~230 px above TikTok's yellow-bag label. Measured from the screenshot and checked on a render.
- **Frame Kaabah (owner, 11 Nov):** complete sentences only, never cut tight — ~0.5 s between lines
  (segment edges from Silero VAD: ~0.25 s before / ~0.35 s after the speech; tighten keep 0.25); overlays
  only on the important points; close-ups of the frame whenever a feature is explained.
- **Caption height and size (owner, 9 Nov — overrides the 72-77 % / size 74 / "top 1600"
  settings below):** "Next time caption atas skit dan kecilkan skit sahaja, bertindih dengan
  produk pun takpe sebab kalau bawah sangat nanti masuk TikTok bertindih dengan posting text
  dan icon beg kuning". Keep the word caption out of the bottom third — TikTok's post text and
  the yellow-bag icon sit there: `word.top` about **1150-1250** (never lower than ~1300) and
  `word.size` about **62**. Overlapping the product is fine; still keep it off the face.
- **DEFAULT FROM 6 NOV — overrides every older caption style below** (owner: "Guna
  caption style sama seperti dalam gambar mesti sama 100%" + "Lepas ni always pakai
  caption style macam dalam gambar" — reference `docs/caption-style-6nov.jpg`): one
  upper-case word at a time, Rubik Mono One (OFL, `assets/fonts/RubikMonoOne-latin.woff2`),
  off-white fill, thin black outline with a fine halftone-dot halo, centred at ~72-77 %
  height (move it only if it would cover a face, label or product), hard cuts, no
  animation. EDL: `caption_style: "word"` with `word: {"font": "Rubik Mono One",
  "size": 74, "top": 1380}`. Template: `videos/kurta-zeke-1/` (build.py, the `WS` block).

- **Split-flap "departure board" style** (owner, 21 Oct: "Caption style untuk
  content ini dan seterusnya gunakan style macam dalam video rujukan caption
  style" — reference in `videos/jus-gout-6/src/ref/`, Drive 1kmDeS6-…):
  two rows of dark flap tiles near the top of the frame, uppercase condensed
  letters (Barlow Condensed, OFL) that scramble left to right before settling;
  keywords in amber, brand names in coral, the rest white. Implemented in
  `videos/jus-gout-6/tools/build.py` (section 5, `brand_words` in the EDL).
- **No other on-screen text panels** (owner, 21 Oct: "Caption lama dah boleh
  buang ya untuk content ni dan seterusnya, gunakan caption style yang baru
  sahaja"): no key-point title boxes — the flap board is the only text.
- **No "TEKAN BEG KUNING" button either** (owner, 22 Oct: "Lepas ni butang
  kuning Tekan beg kuning pun tak perlu ada dah"): EDL `titles` is empty.
- **More overlays** (owner, 22 Oct: "banyakkan overlay yang sesuai"): cover
  most of each sentence with a fitting full-screen cutaway — B-roll or a
  realistic AI photo — and keep the face on camera mainly for the hook and
  short beats in between.
- **Board moves, never covers the face or the product** (owner, 22 Oct:
  "caption pastikan tak menutup wajah dan produk, tak perlu stay di satu
  tempat sahaja"): the board jumps to a new height (150 / 430 / 720 / 1010 /
  1300 px top) whenever the current spot would hide a face (YuNet,
  `tools-shared/face_yunet.onnx`) or the subject/product (remove-background
  mask). Run `python3 tools/flap_place.py` after the edit and photos are
  final; needs `pip install opencv-python-headless`.
- **Reference motion, no hanging** (owner, 21 Oct, Krill #2: "Caption tak nak
  style gantung dah. Buat motion dia sebijik macam video rujukan tu … konsep
  pergerakan tu"): no strings, no swing. Copy the reference's whole concept:
  the board ghosts in (blur + fade); in the hook two rows alternate phrase by
  phrase; then the board drops to one row, a prompt bar under it types the
  spoken words with a blinking amber cursor, and a status panel drops in and
  ticks the key points (EDL `panel`) STANDBY → RUNNING → DONE with a running
  T+ timer. Board and panel ghost-jump (blur out, blur in) when they must
  move; the panel ghosts out if there is no clear spot. Template:
  `videos/aurapep-krill-oil-2/` (build.py section 5, flap_place.py).
- **2 Nov reference style** (Nature's Key Magnesium #2, owner: "Overlay mesti
  sama dengan video rujukan overlay cuma masih ikut peraturan aurat. Caption
  pula ikut video rujukan caption" — refs in Drive folder 1WZgRJ7i… "Hari ni"):
  captions one word at a time, upper case, Archivo Black (OFL), white with a
  black outline and a halftone-dot halo, centred low (~73% height), hard cuts
  (EDL `caption_style: "word"`); overlays = square photo insets in the top
  corners while the speaker lists symptoms (EDL `insets`), full-screen
  cinematic cutaways, white-studio capsule shots. Template:
  `videos/natures-key-mg-2/`. Ask the owner before using it on other videos.
- **2 Nov Infinity reference** (Infinity Probiotics Plus #3, owner: "Kali ni caption
  style ikut sama seratus peratus macam dalam gambar … dan style overlay mesti sama
  seratus peratus dengan video" — refs in Drive folder 1xPV9TTz…): one white upper-case
  Montserrat ExtraBold word at ~68% height with a soft shadow (EDL `caption_style:
  "word2"`); cutaways land with a zoom blur (`fs_style: "ref"`), a bold italic brand title
  on a yellow bar (`brand_title`), a white card dropping from the top (`infocard`, the
  owner's own words only) and small italic sales text (`stamp`). Template:
  `videos/infinity-probiotics-3/`. Said "kali ni", so ask before reusing it.
- Older videos (before 21 Oct) used softer sentence-case captions in Plus
  Jakarta Sans at about 56px; don't go back to that unless the owner asks.

- **Written-explainer videos, no speech (owner, 12 Dec, Roborock F25 RT Gen 2 "Unboxing Day" / "Cleaning Day"):** "Memang
  tak ada bercakap ... video penerangan bertulis. Tulisan tu mesti motion dan font yang premium eksklusif sesuai dengan vibe
  produk" — every USP from the product-page screenshots in detail, silent audio (owner adds his own music), smooth cuts, use
  all clips, **no shot with a woman in it** (children are fine). Style after his reference (light paper page, footage in a
  rounded card, kicker / headline with a red keyword / self-drawing line diagrams; full-frame shots with white type).
  Template: `videos/_unbox/tools/` (shots.py, beats.py, rr.py, render.sh).

## Workflow

- **Keep everything said, 0.5 s gaps (owner, 21 Nov — overrides the 5 Nov "no TikTok-risk lines" rule):**
  "Jangan skip mana mana part saya cakap walaupun awak rasa ada risiko violation ke, hanya potong bahagian yang
  berulang ulang, yang ada bunyi err, atau bahagian yang tak sesuai contoh tablet terjatuh ke ... biar ada gap 0.5 saat
  untuk setiap klip supaya percakapan saya tu jelas ... jangan potong dekat sangat. Caption dan text motion sesuaikan
  ikut tema produk." Keep every spoken line (VAD + whisper word spans), cut only retakes / err / mishaps, 0.2 s before
  + 0.3 s after each clip; caption colours and motion-text cards follow each product's colours. B-roll of the same
  product from other folders may be used. Batch pipeline: `videos/_today/tools/make.py` (+ `specs.py`, `queue.sh`).
- **Every video gets fitting overlays** (owner, 6 Nov: "Semua video ada overlay yang sesuai
  supaya viewer senang faham dan lebih mudah nak tengok video sampai habis"): each
  explanation gets a matching overlay — close-ups of the owner's own product footage
  first, realistic aurat-safe AI photos for situations he describes — so viewers follow
  along and watch to the end.
- **No TikTok-risk lines** (owner, 5 Nov): drop unverified health / medical claims
  (childbirth, fertility, cures, "kajian mengatakan…") and anything else likely to be
  flagged; keep taste, texture, use, pack and promo.

- Transcribe first, cut repeated takes / false starts / long pauses, put the
  strongest hook first.
- **Keep every point the owner makes** (owner, 1 Nov: "Jangan potong semua
  point yang saya nak sampaikan, cukup potong bahagian yang perlu sahaja
  seperti percakapan tersangkut sangkut, yang berulang ulang dan bunyi eerr
  dan seumpamanya"): cut only stumbles, repeated words/takes and fillers —
  never drop a whole point to shorten the video.
- **Overlays must include beautiful product close-ups and the owner using the
  product** (owner, 1 Nov: "Pastikan overlay produk close up yang cantik dan
  juga overlay saya sedang menggunakan produk") — pick these from the owner's
  B-roll first; AI photos only fill the gaps.
- **No draft step** (owner, 19 Oct: "Lepas ni terus render final"): check the
  edit yourself with snapshots, then render the final straight away and send it.
- **Batch folders** (owner, 22 Oct): a folder may hold several talking clips
  (e.g. 5) mixed with usage clips and product close-ups. Make one video per
  talking clip, all in one go. **Every clip in the folder must be used**, and
  **no clip appears in two videos** — except a long clip may be cut into
  different, non-overlapping parts for different videos ("Boleh potong").
  Keep a clip → video table in each EDL `_note` and check nothing is left
  out; send each final as soon as it is done.
- Media of finished projects (sources, transcoded assets, renders — all
  git-ignored, originals on Drive) may be deleted to free disk (owner, 22 Oct).

## Premium affiliate brief (owner, 26 Oct — applies to new videos)

- **Export:** 9:16, **1440×2560, 60 fps** (optical-flow interpolation when the
  source is 30 fps), **~20 Mbps**, MP4 H.264/H.265 (replaces the old
  1080×1920 / 30 fps / under-30 MB encode). Light sharpen (~20%), saturation
  +6%, natural premium grade, true product colours.
- **Clip selection:** use only high-value footage — hands using, opening,
  handling the product, bringing it to camera, label / texture close-ups.
  Reject static product shots, idle hands, dead time, blurry or irrelevant
  shots. **Product rotation / turntable clips may be used** (owner, 28 Oct:
  "Klip putaran produk boleh guna") — the box turning slowly on the table is
  a product hero shot, not a static shot. (In a single-video folder not every clip has to be used; the
  batch-folder "use every clip" rule only applies when the owner asks for it.)
- **Opening (owner, 28 Oct — replaces the old hook effect):** "Untuk permulaan
  video tak perlu ada transition effect, cuma ada satu hook text yang jelas
  berbentuk motion text dan text tu mestilah nampak premium dan kemas sesuai
  dengan tema produk yang dijual". The first clip starts clean — no punch,
  flash, shake or whip — with one clear, premium motion-text hook styled in
  the product's colours and type mood.
- **Other clips:** gentle motion 100–108% (push-in, pull-out, reframe) that
  follows the action, never cropping product details. Clean / match / whip /
  zoom transitions with light SFX; no background music.
- **Overlays:** only where the voice explains benefits, ingredients, features
  or specs; 3D motion (parallax, slight rotation, depth, float, push-in) that
  stays smooth and relevant; never cover faces, demos or labels.
- **Captions:** accurate Malay, 1–2 short lines, keywords highlighted, colours
  from the product theme, style may vary per video, never over face / product /
  labels / overlays / TikTok UI.
- **Voice:** clean up noise, level and clarity; keep the owner's own voice.
- **Conversion:** BOFU / payday — product early, real prices and vouchers only,
  clear CTA. Never invent prices, promos, reviews, benefits or results.
- **Delivery:** only the final MP4 — no drafts, previews or reports; ask only
  for a missing source file or permission.

## Audio

- **No background music** (owner, 15 Oct: "Mulai sekarang tak perlu letak
  background music"). Voice only, plus light SFX where the edit has overlays.
- **Phone-mic recordings get a mic-like voice** (owner, 21 Oct: "saya lupa
  pakai mic … bagi audio nice ya macam pakai mic juga"): run
  `tools/voice.sh assets/a.mp4 [noise_start noise_end]` (template:
  `videos/aurapep-krill-oil-2/`) before building — denoise from a quiet
  stretch, cut room boxiness, warmth + presence EQ, de-ess, compressor,
  light expander, −15 LUFS. Do it whenever the owner says the mic was off.
