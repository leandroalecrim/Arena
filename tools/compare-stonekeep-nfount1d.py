"""Read-only comparison by default; --boards writes evaluation boards, never assets.
Original pixels stay only in the explicitly identified shared tmp reference folder.
"""
import argparse, hashlib, importlib.util, io, json, struct, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.dont_write_bytecode = True
ROOT=Path(__file__).resolve().parents[1]
BASE='248ea2456481407ea26d3e212f1e621b53d754bf'
CACHE=Path('D:/RPG Maker MV/Projects/Arena/tmp')
INSTALL=Path('D:/SteamLibrary/steamapps/common/The Elder Scrolls Arena/ARENA')
def blob(p):
    return subprocess.check_output(['git','-c','safe.directory=*','show',BASE+':'+p],cwd=ROOT)
def read(p): return json.loads(blob(p))
def sha(b): return hashlib.sha256(b).hexdigest()
def metrics(im):
    a=im.getchannel('A');return dict(size=list(im.size),bbox=a.getbbox(),bbox16=a.point(lambda v:255 if v>=16 else 0).getbbox(),bbox128=a.point(lambda v:255 if v>=128 else 0).getbbox(),alphaRange=a.getextrema(),opaque=sum(n for n,v in a.getcolors(im.width*im.height) if v==255))
def inspect(boards=False):
    entry=next(e for e in json.loads((CACHE/'original-review/index.json').read_text()) if e['name']=='NFOUNT1D.DFA')
    with (INSTALL/'GLOBAL.BSA').open('rb') as f:
        nfiles=struct.unpack('<H',f.read(2))[0];f.seek(-18*nfiles,2);directory=f.read(18*nfiles);pos=2;found=None
        for i in range(nfiles):
            row=directory[i*18:(i+1)*18];name=row[:12].split(b'\0')[0].decode('latin1');size=struct.unpack_from('<I',row,14)[0]
            if name=='NFOUNT1D.DFA':found=dict(offset=pos,size=size)
            pos+=size
        assert found==dict(offset=entry['offset'],size=entry['size'])
        f.seek(entry['offset']);raw=f.read(entry['size'])
    pal=(INSTALL/'PAL.COL').read_bytes()[8:];assert len(pal)==768
    mod=importlib.util.spec_from_file_location('existing_reader',ROOT/'tools/check-mage-hammerfell39-sources.py');reader=importlib.util.module_from_spec(mod);mod.loader.exec_module(reader)
    n,u,v,w,h,length=struct.unpack_from('<6H',raw)
    first=reader.rle(raw,12,w*h);at=12+length;changes=[]
    for frame in range(1,n):
        start=at;size,count=struct.unpack_from('<HH',raw,at);at+=4;data=first.copy()
        for _ in range(count):
            pos,num=struct.unpack_from('<HH',raw,at);at+=4;assert pos+num<=len(data);data[pos:pos+num]=raw[at:at+num];at+=num
        changes.append(sum(a!=b for a,b in zip(first,data)))
    assert at<=len(raw)
    trailing=raw[at:] # Preserve/report trailer; do not assert a meaning not established by this reader.
    original=Image.frombytes('P',(w,h),bytes(first));original.putpalette(pal);original.info['transparency']=0;original=original.convert('RGBA')
    file='img/characters/!$Arena_Rihad_Fountain_Reuse_V01.png';b=blob(file);sheet=Image.open(io.BytesIO(b)).convert('RGBA');cell=sheet.crop((96,0,192,144))
    atlasfile='img/tilesets/Arena_Rihad_Interiors_V01_D.png';atlas=Image.open(io.BytesIO(blob(atlasfile))).convert('RGBA');tile=read('doc/arte/RIHAD_INTERIORES_EXPORTS_V01.json')['objects']['fountain']['tile']%256
    part=Image.new('RGBA',(96,96))
    for y in range(2):
        for x in range(2):
            px=(tile+x+y*8)%8*48;py=(tile+x+y*8)//8*48
            part.alpha_composite(atlas.crop((px,py,px+48,py+48)),(x*48,y*48))
    assert cell.crop((0,46,96,142)).tobytes()==part.tobytes()
    inv=read('doc/evidencias/m02-stonekeep-cobertura/inventario.json');refs=[e for e in inv['decor'] if e['resource']=='NFOUNT1D.DFA'];assert len(refs)==1 and refs[0]['original']==[39,30]
    cache=json.loads((CACHE/'m02-objects/39699021.MIF-1.json').read_bytes());assert sum(v==0x801e for v in cache['level']['MAP1'])==1;registry=json.loads((CACHE/'stonekeep-review/texture-associations.json').read_text());assert registry['flats'][30].upper()=='NFOUNT1D.DFA';assert cache['level']['MAP1'][30*90+39]==0x8000|30
    provenance=read('doc/mapas/STONEKEEP_TEXT1_M02.json');assert sha((CACHE/'m02-objects/39699021.MIF-1.json').read_bytes())==provenance['cacheSha256'];inf=(CACHE/'m02-objects/STKEEP1.INF').read_bytes();assert sha(inf)==provenance['decodedInfSha256'];assert b'nfount1d.dfa' in inf.lower()
    m=read('data/Map015.json');x,y=153,93
    near=[dict(id=e['id'],position=[e['x'],e['y']],note=e['note']) for e in m['events'] if e and abs(e['x']-x)<=5 and abs(e['y']-y)<=5]
    grid=[dict(position=[xx,yy],region=m['data'][(5*m['height']+yy)*m['width']+xx]) for yy in range(y-2,y+2) for xx in range(x-1,x+3)]
    result=dict(base=BASE,original=dict(image=metrics(original),resource='NFOUNT1D.DFA',entry=entry,sha256=sha(raw),header=[n,u,v,w,h,length],differentPixelsAgainstBase=changes,parsedBytes=at,trailingBytes=len(trailing),trailingSha256=sha(trailing),paletteSha256=sha((INSTALL/'PAL.COL').read_bytes()),cacheSha256=sha((CACHE/'m02-objects/39699021.MIF-1.json').read_bytes()),infSha256=sha(inf)),reference=refs[0],projected=[153,93],sheet=dict(file=file,sha256=sha(b),**metrics(sheet)),cell=metrics(cell),atlas=dict(file=atlasfile,sha256=sha(blob(atlasfile)),tile=tile,component=metrics(part),samePixelsAsRuntime=True),nearEvents=near,grid=grid,sourceFlor=cache['level']['FLOR'][30*90+39],limits='DFA frames decoded for static comparison, not original execution/timing. Alpha/geometry do not establish collider. No asset export, game build, browser or save access.')
    if boards:
        tmp=CACHE/'stonekeep-nfount1d-reuso';tmp.mkdir(exist_ok=True)
        urban=Image.open(io.BytesIO(blob('img/characters/!Arena_Rihad_Props_V01.png'))).convert('RGBA');well1=urban.crop((96,0,192,144));well2=urban.crop((384,0,480,144))
        board=Image.new('RGB',(840,250),'#32323a');d=ImageDraw.Draw(board)
        for label,im,xx in [('ORIGINAL D 109x110',original,12),('RIHAD fountain 96x144',cell,222),('NWELL1 view 96x144',well1,432),('NWELL2 view 96x144',well2,642)]:
            d.text((xx,10),label,fill='white');board.paste(im,(xx,50),im)
        d.text((12,224),'COMPARISON ONLY - 1:1 pixels - no placement/collision test',fill='white');board.save(tmp/'comparacao-original.png')
        original.save(tmp/'NFOUNT1D-first-frame.png')
        safe=Image.new('RGB',(680,250),'#32323a');d=ImageDraw.Draw(safe);d.text((12,8),'EVALUATION BOARD - EXISTING ART ONLY / 1:1',fill='white');safe.paste(cell,(35,45),cell);safe.paste(well1,(260,45),well1);safe.paste(well2,(480,45),well2);d.text((12,210),'Existing candidates: round fountain / NWELL1 / NWELL2; not a runtime test',fill='white')
        out=ROOT/'doc/evidencias/stonekeep-nfount1d-reuso';out.mkdir(parents=True,exist_ok=True);safe.save(out/'candidatos.png')
        result['localOriginalBoard']=str(tmp/'comparacao-original.png')
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--boards',action='store_true');p.add_argument('--json',action='store_true');a=p.parse_args();r=inspect(a.boards)
    print(json.dumps(r,ensure_ascii=False,indent=2) if a.json else f"NFOUNT1D: {r['original']['header'][0]} frames; cell {r['cell']['size']}; MIF(39,30)->Map015(153,93). Static comparison only.")
