import edge_tts,asyncio,pathlib,subprocess,concurrent.futures
lines=[
"Bagaimana mungkin vonis kasus Silva beredar sepuluh hari sebelum sidang pertama?",
"Kita mundur ke Malang. Rabu, dua puluh lima November.",
"Silva, siswi berusia tujuh belas tahun, dijemput dua remaja sekitar setengah delapan malam.",
"Menurut polisi, Silva kemudian diduga dikeroyok di Kedungkandang.",
"Menjelang tengah malam, keluarga mendapat kabar dari rumah sakit. Silva meninggal dunia.",
"Lalu, dua belas Desember. Sebuah unggahan di Facebook mengklaim para terdakwa sudah divonis mati.",
"Coba lihat tanggal sidangnya.",
"Dua puluh dua Desember. Di Pengadilan Negeri Surabaya, jaksa baru membacakan dakwaan.",
"Empat anak didakwa pembunuhan berencana. Kabar vonis tadi, hoaks.",
"Kalau kamu dapat kabar serupa, cek tanggal dan sumbernya dulu. Ikuti Iksta Works untuk cerita berikutnya."
]
def make(i):
 p=pathlib.Path(f'qa/n{i}.mp3')
 if not p.exists() or p.stat().st_size<1000:asyncio.run(edge_tts.Communicate(lines[i],'id-ID-ArdiNeural',rate='+8%',pitch='-5Hz').save(str(p)))
 print(i,subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)]).decode().strip(),flush=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(make,range(len(lines))))
