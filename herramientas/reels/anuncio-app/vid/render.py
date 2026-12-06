import subprocess, sys, os
from multiprocessing import Pool
from playwright.sync_api import sync_playwright
FPS = 30; TOTAL = 47.5; N = int(TOTAL * FPS); CH = 240
def chunk(i):
    f0, f1 = i * CH, min(N, (i + 1) * CH); out = f"/home/claude/demo/vid/c{i}.mp4"; tmp = f"/home/claude/demo/vid/c{i}.tmp.mp4"
    ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-r",str(FPS),tmp], stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920}); pg.goto("file:///home/claude/demo/vid/escena.html"); pg.evaluate("window.READY"); pg.wait_for_timeout(400)
        for f in range(f0, f1):
            pg.evaluate(f"render({f / FPS})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        b.close()
    ff.stdin.close(); ff.wait()
    if ff.returncode == 0: os.rename(tmp, out)
    return i
if __name__ == "__main__":
    n = (N + CH - 1) // CH
    with Pool(4) as p: print(p.map(chunk, range(n)))
    with open("/home/claude/demo/vid/lista.txt","w") as f: f.write("".join(f"file 'c{i}.mp4'\n" for i in range(n)))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","/home/claude/demo/vid/lista.txt","-c","copy","/home/claude/demo/vid/anuncio-mudo.mp4"], check=True)
    print("listo")
