#include "src/ae_motion_lib.jsxinc"
(function () {
    var root = new File($.fileName).parent.fsName.replace(/\\/g, "/");
    var V = createVoxMotionLib(1080, 1920, 30), F = V.F, log = [], errors = 0;
    function attach(n, folder) {
        var file = new File(root + "/assets/" + n);
        if (!file.exists) throw Error(n + " not found");
        var ft = app.project.importFile(new ImportOptions(file));
        ft.parentFolder = folder;
        return ft;
    }
    var C = ParagraphJustification.CENTER_JUSTIFY;
    try {
        var ft = app.project.items.addFolder("03 / Sources");
        var s = app.project.items.addFolder("02 / Shots");
        var p = attach("Film.mp4", ft);
        var sound = attach("Recut.wav", ft);
        if (Math.round(p.duration * 30) !== 1650) throw Error("Unexpected length: " + p.duration);

        var labels = [
            "Vault Core Opening", "Server Room 4-Layer", "Dhaka Tower 4-Layer",
            "Hacker & 35 Orders", "90deg Floor-to-Wall NY", "Earth 81M Route",
            "Manila Casino 4-Layer", "Walnut Desk Order 05", "War Room 4-Layer PullBack",
            "Marker Fandation Error", "3D Space Typeflight", "Vault Matrix & 3-Row Team",
            "War Room & Curled Press", "Curtain Portal & 3-Layer CRT"
        ];
        var cuts = [0, 51, 156, 279, 378, 521, 702, 816, 944, 999, 1134, 1253, 1385, 1530, 1650];
        var main = V.addComp("Main", 1650, "#141417");
        var shots = V.addComp("01 / Film", 1650, "#141417", s);
        var caps = V.addComp("01 / Subtitle ID", 1650, "#120F0E", s);

        for (var k = 0; k < labels.length; k++) {
            var a = cuts[k], b = cuts[k + 1], n = labels[k];
            var comp = V.addComp("SC" + (k < 9 ? "0" : "") + (k + 1) + "  " + n, b - a, "#141417", s);
            var m = comp.layers.add(p);
            m.startTime = F(-a);
            m.inPoint = 0;
            m.outPoint = F(b - a);
            m.name = "MultiLayer3D / " + n;
            V.placePrecomp(shots, comp, a, b, n);
            main.markerProperty.setValueAtTime(F(a), new MarkerValue(n));
        }

        var cues = [
            [0, 43, "Februari 2016."], [50, 75, "Sebuah printer di"], [75, 112, "Bank Sentral Bangladesh"],
            [115, 136, "tiba-tiba"], [136, 156, "macet total."], [158, 182, "5 Februari."],
            [182, 215, "Akhir pekan di Dhaka."], [216, 246, "Kantor pusat"], [246, 278, "benar-benar kosong."],
            [282, 312, "Dalam hitungan jam,"], [313, 327, "hacker mengirim"], [327, 379, "35 instruksi transfer"],
            [379, 398, "senilai"], [398, 470, "951 juta dolar"], [470, 501, "ke Federal Reserve"],
            [501, 521, "New York."], [524, 549, "Empat transaksi pertama"], [549, 564, "lolos."],
            [566, 608, "81 juta dolar"], [610, 634, "langsung terbang"], [634, 656, "dari New York"],
            [656, 687, "menuju rekening palsu"], [687, 702, "di Manila."], [704, 728, "Uang itu langsung"],
            [728, 765, "masuk meja kasino Filipina"], [766, 797, "dan lenyap hampir"], [797, 816, "tanpa jejak."],
            [818, 845, "Tapi di"], [845, 875, "transaksi kelima,"], [875, 916, "senilai 20 juta dolar"],
            [916, 944, "ke Sri Lanka,"], [944, 959, "bank perantara"], [959, 999, "melihat sesuatu yang janggal."],
            [1002, 1038, "Sang hacker salah ketik."], [1053, 1077, "Mereka menulis"], [1077, 1107, "Fandation,"],
            [1109, 1134, "bukan Foundation."], [1143, 1165, "Salah ketik"], [1166, 1195, "menghentikan"],
            [1196, 1237, "20 juta dolar."], [1255, 1274, "Ketika penyelidik"], [1274, 1308, "membongkar kodenya,"],
            [1311, 1331, "semua jejak"], [1331, 1360, "mengarah ke satu nama."], [1360, 1385, "Lazarus Group."],
            [1387, 1413, "Sejak malam itu,"], [1414, 1444, "sistem perbankan dunia"], [1444, 1471, "dipaksa mengubah"],
            [1471, 1499, "protokol keamanan"], [1499, 1530, "SWIFT selamanya."], [1562, 1608, "81 juta dolar"],
            [1612, 1631, "lolos."]
        ];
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
        V.placePrecomp(main, shots, 0, 1650, "Film / 14 3D scenes");
        V.placePrecomp(main, caps, 0, 1650, "Subtitles / ID").enabled = false;
        var track = main.layers.add(sound);
        track.name = "Edit / ID";
        app.project.save(new File(root + "/Heist_Studio_R6.aep"));
        log.push("Saved Heist_Studio_R6.aep (14 shots, " + cues.length + " captions)");
    } catch (e) {
        log.push("Error " + e.toString() + " line " + (e.line || "?"));
        errors++;
    } finally {
        log.push("DONE totalErrors=" + errors);
        try {
            var z = new File(root + "/qa/ae_build.log");
            z.open("w"); z.write(log.join("\n") + "\n"); z.close();
        } catch (e2) {}
        try { app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES); } catch (e3) {}
        try { app.quit(); } catch (e4) {}
    }
})();
