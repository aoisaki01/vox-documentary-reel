import json
from pathlib import Path
cuts=json.loads(Path('src/cuts.json').read_text())
cues=[
(0,"Bagaimana mungkin vonis"),(33,"kasus Silva beredar"),(55,"sepuluh hari sebelum"),(81,"sidang pertama?"),
(114,"Kita mundur ke Malang."),(169,"Rabu, 25 November."),
(240,"Silva, siswi berusia 17 tahun,"),(308,"dijemput dua remaja"),(351,"sekitar setengah delapan malam."),
(400,"Menurut polisi, Silva kemudian"),(452,"diduga dikeroyok di Kedungkandang."),
(511,"Menjelang tengah malam,"),(552,"keluarga mendapat kabar"),(587,"dari rumah sakit."),(617,"Silva meninggal dunia."),
(677,"Lalu, 12 Desember."),(742,"Sebuah unggahan di Facebook"),(785,"mengklaim para terdakwa"),(820,"sudah divonis mati."),
(861,"Coba lihat tanggal sidangnya."),(921,"22 Desember."),(971,"Di Pengadilan Negeri Surabaya,"),(1030,"jaksa baru membacakan dakwaan."),
(1094,"Empat anak didakwa"),(1128,"pembunuhan berencana."),(1172,"Kabar vonis tadi, hoaks."),
(1244,"Kalau kamu dapat kabar serupa,"),(1295,"cek tanggal dan sumbernya dulu."),(1360,"Ikuti ixtaworks"),(1391,"untuk cerita berikutnya.")]
def tc(n):
 x=round(n*1000/30);return '00:00:%02d,%03d'%(x//1000,x%1000)
items=[[a,b,c] for (a,c),(b,_) in zip(cues,cues[1:]+[(1440,'')])]
Path('Silva_10_Hari.srt').write_text('\n\n'.join(f'{i+1}\n{tc(a)} --> {tc(b)}\n{c}' for i,(a,b,c) in enumerate(items))+'\n',encoding='utf8')
template=Path('../../scripts/diorama3d/ae_packager_template.jsx').read_text(encoding='utf-8-sig')
labels=['Jam','25 November','Silva','Kedungkandang','Rumah sakit','Unggahan','Periksa tanggal','Sidang pertama','Dakwaan','Cek sumber']
s=template[:template.index('var labels =')]+f'var labels = {json.dumps(labels)};\n        var cuts = {cuts};\n        '+template[template.index('var main ='):]
s=s[:s.index('var cues =')]+f'var cues = {json.dumps(items)};\n        '+s[s.index('for (var j = 0; j < cues.length;'):]
s=s.replace('1650','1440').replace('14 shots','10 shots').replace('14 3D scenes','10 scenes').replace('Heist_Studio_R6','Silva_10_Hari').replace('src/ae_motion_lib.jsxinc','../../scripts/ae_motion_lib.jsxinc')
s=s.replace('var file = new File(root + "/assets/" + n);','var file = new File(root + (n=="Silva_10_Hari.mp4" ? "/" : "/assets/") + n);').replace('attach("Film.mp4"','attach("Silva_10_Hari.mp4"').replace('m.startTime =','m.audioEnabled = false; m.startTime =')
s=s.replace('    try {\n        var ft','    if(app.project.numItems>0)throw Error("Open in an empty AE session");\n    try {\n        var ft')
s=s[:s.index('        try { app.project.close')]+'    }\n})();'
s=s.replace('app.project.save(','main.openInViewer();app.project.save(')
Path('Build_Silva.jsx').write_text(s,encoding='utf-8-sig')
