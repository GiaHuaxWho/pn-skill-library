"""Bài mẫu trộn tiếng của một video đồ da 26 giây đã được khen: tiếng thật + mẫu nhấn + nhạc tự gảy + giọng.

Dùng để học cách xếp lớp và mức dB. Mốc khung (gains, danh sách nhát gõ, notes) là của bài mẫu:
thay bằng mốc của video bạn trước khi dùng thật.

python mix_xuong_mau.py --voice voice/voice.mp3 --src src/nguon.mp4 --mau assets/sfx --edl work/edl.json --khung 780

--edl: JSON [[khung_dau, khung_cuoi, [khung_vao_nguon]], ...], ví dụ [[0, 30, [120]], [30, 51, [400]]]
--mau: thư mục có mixkit-830.mp3 (búa gỗ), mixkit-833.mp3 (búa thép), mixkit-1558.mp3 (chìa khóa),
       mixkit-2838.mp3 (vòng kim loại), mixkit-2332.mp3 (một nốt đàn nylon), vai.mp3 (vải), khoa_keo.mp3 (khóa kéo)
Ra: <ra>/mix.m4a, <ra>/fx.wav (để đo bằng scripts/do_asmr.py --fx), <ra>/stems.json
"""
import argparse, json, re, wave
import subprocess as sp
from pathlib import Path
import numpy as np
R = 48000          # tần số lấy mẫu
F = 30             # khung hình mỗi giây
S = R // F         # số mẫu mỗi khung
run = lambda cmd, **k: sp.run(cmd, check=True, **k)
def decoded(path,channels=1,filters='anull'):
    raw=sp.check_output(['ffmpeg','-loglevel','error','-i',str(path),'-vn','-af',filters,'-ar',str(R),'-ac',str(channels),'-f','f32le','-'])
    return np.frombuffer(raw,'<f4').reshape(-1,channels).astype('float64').squeeze()
def analyze(path):
    p=run(['ffmpeg','-hide_banner','-nostats','-i',path,'-vn','-af','loudnorm=I=-12.5:TP=-1.5:LRA=8:print_format=json','-f','null','-'],stderr=sp.PIPE)
    return json.loads(re.search(rb'\{\s*"input_i".+?\}',p.stderr,re.S)[0])
def gain(db):return 10**(db/20)
def mix(voice_path,src,mau,edl,khung,ra):
    mau,ra=Path(mau),Path(ra)
    ra.mkdir(parents=True,exist_ok=True)
    out=str(ra/'mix.m4a')
    samples=khung*S
    music,fx,voice=[np.zeros((samples,2)) for _ in range(3)]
    speech=decoded(voice_path,2)[:samples]
    voice[:len(speech)]=speech
    def put(bus,x,sec,db,pan=0,speed=1,fade=.018,attack=.002):
        if speed!=1:x=np.interp(np.arange(0,len(x)-1,speed),np.arange(len(x)),x)
        j=round(sec*R)
        x=x[:samples-j].copy()
        if len(x)==0:return
        n=min(len(x),round(fade*R))
        x[-n:]*=np.linspace(1,0,n)
        n=min(len(x),round(attack*R))
        x[:n]*=np.linspace(0,1,n)
        x*=gain(db)/(max(abs(x).max(),1e-8))
        bus[j:j+len(x)]+=x[:,None]*np.sqrt([1-pan,1+pan])
    # Production audio is sample-locked to the tool in the principal pane.
    loc=decoded(src,filters='highpass=f=88,lowpass=f=13200')
    gains={0:-13.3,30:-14.8,51:-15,73:-13.2,118:-16,146:-13.2,177:-22.5,
           218:-16,336:-23,378:-18,421:-17,558:-19,585:-19,604:-18.5,656:-23,680:-21}
    for a,b,vao,*_ in edl:
        if a in gains:put(fx,loc[vao[0]*S:(vao[0]+b-a)*S],a/F,gains[a],-.07 if a<218 else .07,fade=.009,attack=.001)
    for f,pan,db in [(394,.16,-22),(494,-.20,-22)]:
        put(fx,loc[f*S:(f+45)*S],73/F,db,pan)
    def mk(id):return decoded(mau/f'mixkit-{id}.mp3',filters='highpass=f=65')
    wood,iron,key,ring=map(mk,[830,833,1558,2838])
    for j,f in enumerate([1,16,31,52,74,85,96,119,147,162,171,219,422,430,438,604,618,631,657,681,712,748]):
        vel=-16 if f in (1,74,171,422,604) else -21 if f<658 else -25
        put(fx,wood[int(.106*R):],f/F-.004,vel,(-1)**j*.10,.76+.049*(j%6))
        if f in (1,74,171,438,604):put(fx,iron[int(.095*R):],f/F-.005,-25,.13,.81,fade=.16)
    cloth=decoded(mau/'vai.mp3',filters='highpass=f=140,lowpass=f=8200')
    for f,db,rate,pan in [(253,-22,1.24,-.17),(333,-20,1.12,.16),(361,-22,1.38,.18),(445,-19,.87,-.28),(490,-18,1.16,.27),(580,-22,1.28,.13)]:
        put(fx,cloth[int(.58*R):],f/F,db,pan,rate,.084)
    put(fx,key[round(.18*R):],8.48,-21,.24,1.13)
    put(fx,ring[:round(.45*R)],17.436,-21,-.20,.88)
    zipper=decoded(mau/'khoa_keo.mp3')
    put(fx,zipper,18.663,-16,.13,.83)
    put(fx,key,19.41,-17,.23,.96)
    put(fx,ring[:round(.68*R)],19.77,-21,-.1,.93)
    # Fingerstyle score in D, sampled nylon plus softly sustained bass.
    guitar=mk(2332)[round(.157*R):]
    notes=[
     (7.24,38,0),(7.28,57,-1),(7.67,62,-2),(8.09,64,-3),(8.54,66,0),(9.28,62,1),
     (9.74,35,0),(9.81,54,-2),(10.24,57,-2),(10.76,62,0),(11.36,66,-2),(11.85,64,-1),
     (12.46,31,0),(12.55,55,-2),(12.98,59,-2),(13.47,62,-3),
     (14.05,38,-2),(14.47,57,-2),(14.98,66,1),(15.44,69,-2),(15.93,64,-2),
     (16.38,35,0),(16.46,59,-2),(16.93,62,-2),(17.44,66,-2),(17.99,62,0),
     (18.57,31,0),(18.64,55,-1),(19.14,59,-3),(19.98,33,-1),(20.04,57,-2),(20.51,64,-2),
     (21.00,62,-3),(21.49,57,0),(21.91,38,0),(21.99,54,-2),(22.42,57,-3),(22.93,62,0),
     (23.41,64,-2),(23.89,66,-3),(24.53,38,0),(24.59,57,0),(24.68,62,1),(25.07,69,-3)]
    for j,(at,midi,vel) in enumerate(notes):
        hz=440*2**((midi-69)/12)
        if midi<46:
            t=np.arange(round(R*3.1))/R
            ph=t*hz*2*np.pi
            bass=(np.sin(ph)+.43*np.sin(2*ph)+.22*np.sin(3*ph))*np.exp(-1.27*t)*(1-np.exp(-23*t))
            put(music,bass,at,-27+vel,0,1,.28)
        else:
            speed=hz/415
            note=np.interp(np.arange(0,len(guitar)-1,speed),np.arange(len(guitar)),guitar)
            t=np.arange(len(note))/R
            note*=np.minimum(1,t/.077)**1.2*np.exp(-.34*t)
            put(music,note,at,-21+vel,[-.26,.28,.05][j%3],fade=.16)
    dry=music.copy()
    for j,(dt,amount) in enumerate([(.029,.14),(.053,.12),(.085,.10),(.151,.08),(.218,.065),(.336,.072),(.487,.047),(.675,.04)]):
        ds=round(dt*R)
        music[ds:]+=dry[:-ds,::(-1 if j%2 else 1)]*amount
    # Duck the instruments at syllables without changing the narrator's timing.
    rms=np.sqrt((voice**2).reshape(-1,480,2).mean((1,2))) if samples%480==0 else np.sqrt((voice**2).reshape(-1,320,2).mean((1,2)))
    env=np.convolve(np.clip(rms/.078,0,1),np.hanning(35)/17,'same')
    music*=np.repeat(1-.31*env,samples//len(env))[:,None]
    music[-R:]*=(np.cos(np.linspace(0,np.pi/2,R))**2)[:,None]
    fx[-6000:]*=np.linspace(1,0,6000)[:,None]
    stems={}
    for name,bus in [('voice',voice),('fx',fx),('music',music)]:
        stems[name]=round(float(20*np.log10(np.sqrt(np.mean(bus**2)))),2)
    (ra/'stems.json').write_text(json.dumps(stems),encoding='utf8')
    with wave.open(str(ra/'fx.wav'),'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(R)
        w.writeframes((np.clip(fx,-1,1)*32767).astype('<i2').tobytes())
    data=voice+fx+music
    # Short linked look-ahead limiter, then verify the decoded AAC on every pass.
    db=2.85
    ceiling=-2.18
    for j in range(6):
        y=data*gain(db)
        pk=np.max(np.abs(y).reshape(-1,64,2),axis=(1,2))
        red=np.minimum(1,gain(ceiling)/np.maximum(.00001,pk))
        red=np.min(np.lib.stride_tricks.sliding_window_view(np.pad(red,(9,6),constant_values=1),16),axis=-1)
        red=np.convolve(np.pad(red,5,constant_values=1),np.hanning(11)/5,'valid')
        y*=np.interp(np.arange(len(y)),np.arange(len(red))*64+31.5,red)[:,None]
        run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','pipe:0','-c:a','aac','-b:a','320k',out],input=y.astype('<f4').tobytes())
        values=analyze(out)
        level,peak=map(float,(values['input_i'],values['input_tp']))
        print('AAC',level,peak,stems,flush=True)
        if abs(level+12.50)<.035 and peak<=-1.55:break
        db+=-12.5-level
        if peak>-1.55:ceiling-=peak+1.72
    else:raise RuntimeError('AAC outside limits')

def main():
    ap=argparse.ArgumentParser(description='Trộn tiếng theo bài mẫu ASMR đồ da')
    ap.add_argument('--voice',required=True,help='giọng đọc')
    ap.add_argument('--src',required=True,help='clip nguồn còn tiếng thật, 30 fps')
    ap.add_argument('--mau',required=True,help='thư mục mẫu tiếng (xem đầu file)')
    ap.add_argument('--edl',required=True,help='bảng cắt dạng JSON (xem đầu file)')
    ap.add_argument('--khung',type=int,required=True,help='tổng số khung của video, 30 khung mỗi giây')
    ap.add_argument('--ra',default='work',help='thư mục ghi kết quả')
    a=ap.parse_args()
    mix(a.voice,a.src,a.mau,json.loads(Path(a.edl).read_text(encoding='utf-8-sig')),a.khung,a.ra)


if __name__=='__main__':
    main()
