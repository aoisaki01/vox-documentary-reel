#include "../../scripts/ae_motion_lib.jsxinc"
(function () {
    var root = new File($.fileName).parent.fsName.replace(/\\/g, "/");
    var V = createVoxMotionLib(1080, 1920, 30), F = V.F, log = [], errors = 0;
    function attach(n, folder) {
        var file = new File(root + (n=="Silva_10_Hari.mp4" ? "/" : "/assets/") + n);
        if (!file.exists) throw Error(n + " not found");
        var ft = app.project.importFile(new ImportOptions(file));
        ft.parentFolder = folder;
        return ft;
    }
    var C = ParagraphJustification.CENTER_JUSTIFY;
    if(app.project.numItems>0)throw Error("Open in an empty AE session");
    try {
        var ft = app.project.items.addFolder("03 / Sources");
        var s = app.project.items.addFolder("02 / Shots");
        var p = attach("Silva_10_Hari.mp4", ft);
        var sound = attach("Recut.wav", ft);
        if (Math.round(p.duration * 30) !== 1440) throw Error("Unexpected length: " + p.duration);

        var labels = ["Jam", "25 November", "Silva", "Kedungkandang", "Rumah sakit", "Unggahan", "Periksa tanggal", "Sidang pertama", "Dakwaan", "Cek sumber"];
        var cuts = [0, 114, 240, 400, 511, 677, 861, 921, 1094, 1244, 1440];
        var main = V.addComp("Main", 1440, "#141417");
        var shots = V.addComp("01 / Film", 1440, "#141417", s);
        var caps = V.addComp("01 / Subtitle ID", 1440, "#120F0E", s);

        for (var k = 0; k < labels.length; k++) {
            var a = cuts[k], b = cuts[k + 1], n = labels[k];
            var comp = V.addComp("SC" + (k < 9 ? "0" : "") + (k + 1) + "  " + n, b - a, "#141417", s);
            var m = comp.layers.add(p);
            m.audioEnabled = false; m.startTime = F(-a);
            m.inPoint = 0;
            m.outPoint = F(b - a);
            m.name = "MultiLayer3D / " + n;
            V.placePrecomp(shots, comp, a, b, n);
            main.markerProperty.setValueAtTime(F(a), new MarkerValue(n));
        }

        var cues = [[0, 33, "Bagaimana mungkin vonis"], [33, 55, "kasus Silva beredar"], [55, 81, "sepuluh hari sebelum"], [81, 114, "sidang pertama?"], [114, 169, "Kita mundur ke Malang."], [169, 240, "Rabu, 25 November."], [240, 308, "Silva, siswi berusia 17 tahun,"], [308, 351, "dijemput dua remaja"], [351, 400, "sekitar setengah delapan malam."], [400, 452, "Menurut polisi, Silva kemudian"], [452, 511, "diduga dikeroyok di Kedungkandang."], [511, 552, "Menjelang tengah malam,"], [552, 587, "keluarga mendapat kabar"], [587, 617, "dari rumah sakit."], [617, 677, "Silva meninggal dunia."], [677, 742, "Lalu, 12 Desember."], [742, 785, "Sebuah unggahan di Facebook"], [785, 820, "mengklaim para terdakwa"], [820, 861, "sudah divonis mati."], [861, 921, "Coba lihat tanggal sidangnya."], [921, 971, "22 Desember."], [971, 1030, "Di Pengadilan Negeri Surabaya,"], [1030, 1094, "jaksa baru membacakan dakwaan."], [1094, 1128, "Empat anak didakwa"], [1128, 1172, "pembunuhan berencana."], [1172, 1244, "Kabar vonis tadi, hoaks."], [1244, 1295, "Kalau kamu dapat kabar serupa,"], [1295, 1360, "cek tanggal dan sumbernya dulu."], [1360, 1391, "Ikuti ixtaworks"], [1391, 1440, "untuk cerita berikutnya."]];
        for (var j = 0; j < cues.length; j++) {
            var c = cues[j], st = c[0], end = c[1], cap = c[2];
            var ww = cap.length * 25.37 + 58, yy = (st >= 1530) ? 1465 : 1510;
            var plate = V.makeRectShape(caps, "Band / " + st, ww, 78, 7, "#121211", [540, yy], st, end);
            V.alpha(plate, 82);
            var txt = V.addTextLayer(caps, "ID / " + cap, cap, "Consolas", 46, "#FFFDF4", 0, C, [540, yy - 1], st, end);
            if (!j || st - cues[j - 1][1] > 2) {
                V.pan(txt, [st, [540, yy + 12], st + 5, [540, yy - 1]], 1.3, 0);
                V.pan(plate, [st, [540, yy + 13], st + 5, [540, yy]], 1.3, 0);
                V.alpha(txt, [st, 62, st + 3, 100]);
                V.alpha(plate, [st, 37, st + 3, 82]);
            }
        }
        V.placePrecomp(main, shots, 0, 1440, "Film / 10 scenes");
        V.placePrecomp(main, caps, 0, 1440, "Subtitles / ID").enabled = false;
        var track = main.layers.add(sound);
        track.name = "Edit / ID";
        main.openInViewer();app.project.save(new File(root + "/Silva_10_Hari.aep"));
        log.push("Saved Silva_10_Hari.aep (10 shots, " + cues.length + " captions)");
    } catch (e) {
        log.push("Error " + e.toString() + " line " + (e.line || "?"));
        errors++;
    } finally {
        log.push("DONE totalErrors=" + errors);
        try {
            var z = new File(root + "/qa/ae_build.log");
            z.open("w"); z.write(log.join("\n") + "\n"); z.close();
        } catch (e2) {}
    }
})();