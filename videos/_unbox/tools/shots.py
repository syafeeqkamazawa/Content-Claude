"""Shot lists for the two Roborock F25 RT Gen 2 videos (owner, 12 Dec: no speech, written explanation only).
Each shot: (id, clip, in, out, out_duration). Speed = (out-in)/dur; fast shots get a short frame blend (tmix) so the
time-lapse stays smooth. Cut with: python3 tools/shots.py [u|c] -> shots/<id>.mp4 (1080x1920, 60 fps, no audio)."""
import subprocess, sys
from pathlib import Path
D = Path(__file__).resolve().parent.parent
U = [  # Unboxing Day: 170205 (parcel -> box), 110237 (parts out, assembly, water, dock), 111145 (base close-up)
    ("u01", "20261210_170205", 0.5, 8, 3.2), ("u02", "20261210_170205", 16, 76, 6.0), ("u03", "20261210_170205", 76, 98, 5.0),
    ("u04", "20261210_170205", 100, 124, 5.0), ("u05", "20261210_170205", 124, 196, 5.0), ("u06", "20261210_170205", 196, 226, 6.0),
    ("u07", "20261210_170205", 226, 250, 4.0), ("u08", "20261211_110237", 6, 20, 4.0), ("u09", "20261211_110237", 44, 62, 4.0),
    ("u10", "20261211_110237", 76, 100, 4.5), ("u11", "20261211_111145", 0.5, 11.5, 6.0), ("u12", "20261211_110237", 210, 242, 6.0),
    ("u13", "20261211_110237", 315, 345, 4.5), ("u14", "20261211_110237", 348, 360, 4.0), ("u15", "20261211_110237", 470, 492, 6.0),
    ("u16", "20261211_110237", 505, 530, 6.0), ("u17", "20261211_110237", 600, 615, 4.0), ("u18", "20261211_110237", 630, 650, 4.5),
    ("u19", "20261211_110237", 735, 750, 4.5)]
C = [  # Cleaning Day: 181902 (POV), 112215 (wide; 246-252 and 310-332 have a woman -> never used; 181902 341.5-347 too), 110737, 112132, 112101
    ("c01", "20261212_181902", 0, 14, 4.0), ("c02", "20261211_110737", 6, 20, 4.0), ("c03", "20261212_181902", 52, 62, 4.0),
    ("c04", "20261212_181902", 66, 84, 5.0), ("c05", "20261212_181902", 84, 100, 5.0), ("c06", "20261212_181902", 101, 126, 5.0),
    ("c07", "20261212_181902", 154, 176, 6.0), ("c08", "20261212_181902", 200, 232, 7.0), ("c09", "20261212_181902", 232, 248, 5.0),
    ("c10", "20261211_112215", 8, 24, 4.0), ("c11", "20261211_112215", 140, 156, 4.0), ("c12", "20261212_181902", 276, 300, 5.0),
    ("c13", "20261212_181902", 300, 326, 5.0), ("c14", "20261211_112215", 256, 284, 4.5), ("c15", "20261211_112215", 420, 450, 4.5),
    ("c16", "20261212_181902", 336, 341, 3.0), ("c17", "20261212_112132", 0, 12, 5.0), ("c18", "20261212_112132", 12, 25, 6.0),
    ("c19", "20261212_181902", 414, 426, 4.0), ("c20", "20261212_112101", 0, 7.4, 4.0)]
SHOTS = {"u": U, "c": C}


def cut(sid, clip, a, b, dur, force=False):
    out = D / f"shots/{sid}.mp4"
    if out.exists() and not force:
        return
    out.parent.mkdir(exist_ok=True)
    k = (b - a) / dur
    blend = f"tmix=frames={min(6, max(2, round(k / 2)))}," if k >= 3 else ""
    vf = f"{blend}setpts=(PTS-STARTPTS)/{k:.5f},fps=60,scale=1080:1920:flags=lanczos,setsar=1,trim=duration={dur}"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a + 0.2), "-i", str(D / f"src/{clip}.mp4"),
                    "-vf", vf, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-g", "30",
                    str(out)], check=True)
    print(sid, f"x{k:.2f}", flush=True)


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    keys = sys.argv[1] if len(sys.argv) > 1 else "uc"
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(lambda s: cut(*s), [s for k in keys for s in SHOTS[k]]))
