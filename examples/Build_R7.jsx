// Build_R7.jsx - Smooth Graphs, Zero-Jitter Paper, Radial Vignette Blur, Impact Turbulence, Galway S07 & 15fps Cadence (Pure ASCII ES3 Headless AE 2024)
// Project: rea_ig_DhfXhSQuWc5 (EarnEdits.com Vox-Style Master Revision R7)
// Target: 1080x1920 @ 30.0 fps CFR container (15fps editorial cadence + 10fps collage), 1292 frames (f0000..f1291, 43.066667s)
// Guardrails: NO app.project.close(), NO app.newProject(), NO ADBE Lumetri, Pure ASCII ES3

(function () {
    var REV_DIR  = new File($.fileName).parent.fsName.replace(/\\/g, "/");
    var PROJ_DIR = new File($.fileName).parent.parent.fsName.replace(/\\/g, "/");
    var PLATES   = PROJ_DIR + "/rev05/assets";
    var AUDIO    = PLATES + "/parity_audio.wav";
    var OUT_AEP  = REV_DIR + "/Vox_R7.aep";
    var LOG_PATH = REV_DIR + "/qa/build_r7.log";

    var W = 1080;
    var H = 1920;
    var FPS = 30.0;
    var TOTAL_F = 1292;
    var DUR = TOTAL_F / FPS;

    var logLines = [];
    var totalErrors = 0;

    function log(msg) { logLines.push(msg); }

    function flushLog() {
        var f = new File(LOG_PATH);
        f.parent.create();
        f.open("w");
        f.encoding = "UTF-8";
        f.write(logLines.join("\r\n") + "\r\n");
        f.close();
    }

    function safeRun(label, fn) {
        try { fn(); } catch (e) {
            totalErrors++;
            log("ERROR [" + label + "]: " + e.toString() + " (line " + e.line + ")");
        }
    }

    function F(n) { return n / FPS; }

    function rgb(hexStr) {
        var h = hexStr.replace("#", "");
        return [
            parseInt(h.substr(0, 2), 16) / 255.0,
            parseInt(h.substr(2, 2), 16) / 255.0,
            parseInt(h.substr(4, 2), 16) / 255.0
        ];
    }

    function makeFolder(name, parent) {
        var f = app.project.items.addFolder(name);
        if (parent) f.parentFolder = parent;
        return f;
    }

    function importItem(filePath, parent) {
        var f = new File(filePath);
        if (!f.exists) throw new Error("Missing file: " + filePath);
        var item = app.project.importFile(new ImportOptions(f));
        if (parent) item.parentFolder = parent;
        return item;
    }

    function makeNull(comp, name, is3D, inF, outF) {
        var n = comp.layers.addNull(comp.duration);
        n.name = name;
        n.threeDLayer = !!is3D;
        var trG = n.property("ADBE Transform Group");
        trG.property("ADBE Anchor Point").setValue(is3D ? [0, 0, 0] : [0, 0]);
        trG.property("ADBE Position").setValue(is3D ? [0, 0, 0] : [0, 0]);
        if (inF !== undefined) n.inPoint = F(inF);
        if (outF !== undefined) n.outPoint = F(outF);
        return n;
    }

    function parentAt(child, parent, localPos) {
        child.parent = parent;
        var p = localPos || (child.threeDLayer ? [0, 0, 0] : [0, 0]);
        child.property("ADBE Transform Group").property("ADBE Position").setValue(p);
        return child;
    }

    // Cinema Bezier Speed-Graph Engine: 100% smooth Easy Ease In/Out (68-92% stops, 52% continuous pass-through, 0 linear!)
    var graphKeys = 0, graphMoving = 0, graphLinear = 0;
    function smoothKeys(p, ts, vs, infIn, infOut, hold, openIn, openOut) {
        if (!p) throw Error("No animation property");
        var len = vs.length, i, j, a = [], m = [], h = [], v = [], spatial = p.isSpatial;
        if (!len) return;
        for (i = 0; i < len; i++) {
            p.setValueAtTime(ts[i], vs[i]);
            var key = p.keyValue(p.nearestKeyIndex(ts[i]));
            a.push(typeof key == "number" ? [key] : key);
        }
        if (len == 1) return;
        if (hold) {
            for (i = 0; i < len; i++) {
                p.setInterpolationTypeAtKey(i + 1, KeyframeInterpolationType.HOLD, KeyframeInterpolationType.HOLD);
            }
            return;
        }
        var dim = a[0].length;
        function norm(vec) {
            var sq = 0;
            for (var d = 0; d < vec.length; d++) sq += vec[d] * vec[d];
            return Math.sqrt(sq);
        }
        for (i = 0; i < len - 1; i++) {
            var dt = Math.max(0.00001, ts[i + 1] - ts[i]);
            h.push(dt);
            v[i] = [];
            for (j = 0; j < dim; j++) v[i][j] = (a[i + 1][j] - a[i][j]) / dt;
        }
        for (i = 0; i < len; i++) {
            m[i] = [];
            for (j = 0; j < dim; j++) {
                var speed = 0;
                if (i == 0) speed = v[0][j] * (openIn === undefined ? 0 : openIn);
                else if (i == len - 1) speed = v[len - 2][j] * (openOut === undefined ? 0 : openOut);
                else {
                    var u = v[i - 1][j], w = v[i][j], l = h[i - 1], r = h[i];
                    if (spatial) {
                        speed = (u * r + w * l) / (l + r);
                    } else if (u * w > 0) {
                        speed = 3 * (l + r) / ((2 * r + l) / u + (r + 2 * l) / w);
                    }
                }
                m[i][j] = speed;
            }
            if (spatial && i > 0 && i < len - 1) {
                var a1 = norm(v[i - 1]), b1 = norm(v[i]), q = norm(m[i]), dot = 0;
                for (j = 0; j < dim; j++) dot += v[i - 1][j] * v[i][j];
                var cosine = dot / Math.max(0.00001, a1 * b1), lim = Math.min(a1, b1) * 1.38;
                var ratio = Math.min(1, lim / Math.max(0.00001, q)) * Math.min(1, Math.max(0, (cosine + 1) * 1.25));
                for (j = 0; j < dim; j++) m[i][j] *= ratio;
            }
        }
        for (i = 0; i < len; i++) {
            var ki = i + 1;
            p.setInterpolationTypeAtKey(ki, KeyframeInterpolationType.BEZIER, KeyframeInterpolationType.BEZIER);
            p.setTemporalAutoBezierAtKey(ki, false);
            p.setTemporalContinuousAtKey(ki, false);
            var ti = [], to = [], ie = [], oe = [];
            var isStop = (norm(m[i]) <= 0.01);
            // Rich smooth Easy Ease In/Out everywhere (never weak default 33%!)
            var ei = isStop ? 70 : 52;
            var eo = isStop ? 70 : 52;
            if (len == 2) {
                if (typeof infIn == "number" && infIn >= 5 && typeof infOut == "number" && infOut >= 5) {
                    // Explicit asymmetric cinema curve (e.g. Galway ExpoOut: out=14, in=92)
                    eo = Math.min(92, Math.max(10, infOut));
                    ei = Math.min(94, Math.max(10, infIn));
                } else {
                    // Universal velvet S-curve Easy Ease In/Out (74% / 74%)
                    ei = 74;
                    eo = 74;
                }
            } else if (typeof infIn == "number" && infIn >= 40) {
                ei = Math.min(84, infIn);
                eo = Math.min(84, typeof infOut == "number" ? infOut : infIn);
            }
            for (j = 0; j < (spatial ? 1 : dim); j++) {
                var vel = spatial ? norm(m[i]) : m[i][j];
                ie.push(new KeyframeEase(vel, ei));
                oe.push(new KeyframeEase(vel, eo));
            }
            if (spatial) {
                for (j = 0; j < dim; j++) {
                    ti.push(i > 0 ? -m[i][j] * h[i - 1] * ei * 0.0085 : 0);
                    to.push(i < len - 1 ? m[i][j] * h[i] * eo * 0.0085 : 0);
                }
                p.setSpatialAutoBezierAtKey(ki, false);
                p.setSpatialContinuousAtKey(ki, false);
                p.setSpatialTangentsAtKey(ki, ti, to);
            }
            p.setTemporalEaseAtKey(ki, ie, oe);
            graphKeys++;
            if (norm(m[i]) > 0.01) graphMoving++;
        }
    }

    function setKeys(prop, times, vals, inInf, outInf, isHold) {
        // Never leave non-HOLD keys linear (0.1/0.1 upgraded to silky 64/64 Easy Ease In/Out!)
        var eIn  = (inInf === 0.1 || inInf === undefined) ? 68 : inInf;
        var eOut = (outInf === 0.1 || outInf === undefined) ? 68 : outInf;
        smoothKeys(prop, times, vals, eIn, eOut, isHold, 0, 0);
    }

    // Galway ExpoOut: snappy launch (12% out) -> velvet deceleration settle (92% in)!
    function setGalwayExpoOut(prop, t0, t1, v0, v1) {
        smoothKeys(prop, [t0, t1], [v0, v1], 92, 12, false, 0, 0);
    }

    function track(p, values, initial, finishRate) {
        var a = [], b = [];
        for (var i = 0; i < values.length; i += 2) {
            a.push(F(values[i]));
            b.push(values[i + 1]);
        }
        smoothKeys(p, a, b, 70, 70, false, initial, finishRate);
    }

    function pan(l, x, into, out) { track(tr(l, "Position"), x, into, out); }
    function zoom(l, x, into, out) {
        var a = [];
        for (var i = 0; i < x.length; i += 2) a.push(x[i], [x[i + 1], x[i + 1]]);
        track(tr(l, "Scale"), a, into, out);
    }

    function addTile(layer) {
        var eff = layer.property("ADBE Effect Parade").addProperty("ADBE Tile");
        try {
            eff.property("ADBE Tile-0004").setValue(135);
            eff.property("ADBE Tile-0005").setValue(135);
            eff.property("ADBE Tile-0006").setValue(1);
        } catch (e) {}
        return eff;
    }

    function addDirBlur(layer, dirDeg, len) {
        var eff = layer.property("ADBE Effect Parade").addProperty("ADBE Motion Blur");
        eff.property("ADBE Motion Blur-0001").setValue(dirDeg);
        eff.property("ADBE Motion Blur-0002").setValue(len);
        return eff;
    }

    function addGaussBlur(layer, amount) {
        var eff = layer.property("ADBE Effect Parade").addProperty("ADBE Gaussian Blur 2");
        eff.property("ADBE Gaussian Blur 2-0001").setValue(amount);
        try { eff.property("ADBE Gaussian Blur 2-0003").setValue(1); } catch (e) {}
        return eff;
    }

    function addExposure(layer, ev) {
        var eff = layer.property("ADBE Effect Parade").addProperty("ADBE Exposure2");
        eff.property("ADBE Exposure2-0003").setValue(ev);
        return eff;
    }

    function addGlow(layer, thresh01, radius, intensity) {
        var eff = layer.property("ADBE Effect Parade").addProperty("ADBE Glo2");
        try {
            var tp = eff.property("ADBE Glo2-0002");
            var fullScale = (tp.value > 0) ? (tp.value / 0.60) : 255.0;
            tp.setValue(thresh01 * fullScale);
            eff.property("ADBE Glo2-0003").setValue(radius);
            eff.property("ADBE Glo2-0004").setValue(intensity);
        } catch (e) {}
        return eff;
    }

    function addDropShadow(layer, opacity255, dir, dist, soft) {
        var eff = layer.property("ADBE Effect Parade").addProperty("ADBE Drop Shadow");
        try {
            eff.property("ADBE Drop Shadow-0002").setValue(opacity255);
            eff.property("ADBE Drop Shadow-0003").setValue(dir);
            eff.property("ADBE Drop Shadow-0004").setValue(dist);
            eff.property("ADBE Drop Shadow-0005").setValue(soft);
        } catch (e) {}
        return eff;
    }

    function addTint(layer, blackHex, whiteHex, amtPct) {
        var eff = layer.property("ADBE Effect Parade").addProperty("ADBE Tint");
        eff.property("ADBE Tint-0001").setValue(rgb(blackHex));
        eff.property("ADBE Tint-0002").setValue(rgb(whiteHex));
        eff.property("ADBE Tint-0003").setValue(amtPct);
        return eff;
    }

    function addPosterize(comp, name, fpsVal, inF, outF) {
        var adj = addAdj(comp, name, inF, outF);
        var pt = adj.property("ADBE Effect Parade").addProperty("ADBE Posterize Time");
        pt.property(1).setValue(fpsVal);
        return adj;
    }

    function addTextLayer(comp, name, txtStr, fontName, fontSize, fillHex, tracking, just, posXY, inF, outF) {
        var lyr = comp.layers.addText(txtStr);
        lyr.name = name;
        var sp = lyr.property("ADBE Text Properties").property("ADBE Text Document");
        var td = sp.value;
        td.resetCharStyle();
        td.text = txtStr;
        try { td.font = fontName; } catch (e) { td.font = "Arial-BoldMT"; log("WARN font fallback: " + fontName); }
        td.fontSize = fontSize;
        td.fillColor = rgb(fillHex);
        td.applyFill = true;
        td.applyStroke = false;
        td.baselineShift = 0;
        td.fauxBold = false;
        td.fauxItalic = false;
        td.tracking = tracking || 0;
        if (just !== undefined) td.justification = just;
        sp.setValue(td);
        try {
            var r = lyr.sourceRectAtTime(F(Math.min(inF + 1, outF - 1)), false);
            lyr.property("ADBE Transform Group").property("ADBE Anchor Point").setValue([r.left + r.width / 2.0, r.top + r.height / 2.0]);
        } catch (e) {}
        lyr.property("ADBE Transform Group").property("ADBE Position").setValue(posXY);
        if (inF !== undefined) lyr.inPoint = F(inF);
        if (outF !== undefined) lyr.outPoint = F(outF);
        return lyr;
    }

    function addAdj(comp, name, inF, outF) {
        var s = comp.layers.addSolid([1, 1, 1], name, comp.width, comp.height, 1.0, comp.duration);
        s.adjustmentLayer = true;
        if (inF !== undefined) s.inPoint = F(inF);
        if (outF !== undefined) s.outPoint = F(outF);
        return s;
    }

    function makeRectShape(comp, name, w, h, roundR, fillHex, posXY, inF, outF) {
        var sh = comp.layers.addShape();
        sh.name = name;
        var grp = sh.property("ADBE Root Vectors Group").addProperty("ADBE Vector Group");
        var rc = grp.property("ADBE Vectors Group").addProperty("ADBE Vector Shape - Rect");
        rc.property("ADBE Vector Rect Size").setValue([w, h]);
        if (roundR > 0) rc.property("ADBE Vector Rect Roundness").setValue(roundR);
        var fl = grp.property("ADBE Vectors Group").addProperty("ADBE Vector Graphic - Fill");
        fl.property("ADBE Vector Fill Color").setValue(rgb(fillHex));
        sh.property("ADBE Transform Group").property("ADBE Position").setValue(posXY);
        if (inF !== undefined) sh.inPoint = F(inF);
        if (outF !== undefined) sh.outPoint = F(outF);
        return sh;
    }

    function makeStrokePath(comp, name, verts, inTans, outTans, closed, strokeHex, strokeW, inF, outF) {
        var sh = comp.layers.addShape();
        sh.name = name;
        var grp = sh.property("ADBE Root Vectors Group").addProperty("ADBE Vector Group");
        var sp = grp.property("ADBE Vectors Group").addProperty("ADBE Vector Shape - Group");
        var shapeObj = new Shape();
        shapeObj.vertices = verts;
        if (inTans) shapeObj.inTangents = inTans;
        if (outTans) shapeObj.outTangents = outTans;
        shapeObj.closed = !!closed;
        sp.property("ADBE Vector Shape").setValue(shapeObj);
        var st = grp.property("ADBE Vectors Group").addProperty("ADBE Vector Graphic - Stroke");
        st.property("ADBE Vector Stroke Color").setValue(rgb(strokeHex));
        st.property("ADBE Vector Stroke Width").setValue(strokeW);
        try { st.property("ADBE Vector Stroke Line Cap").setValue(2); } catch (e) {}
        try { st.property("ADBE Vector Stroke Line Join").setValue(2); } catch (e) {}
        var trim = grp.property("ADBE Vectors Group").addProperty("ADBE Vector Filter - Trim");
        sh.property("ADBE Transform Group").property("ADBE Position").setValue([0, 0]);
        sh.property("ADBE Transform Group").property("ADBE Anchor Point").setValue([0, 0]);
        if (inF !== undefined) sh.inPoint = F(inF);
        if (outF !== undefined) sh.outPoint = F(outF);
        return { layer: sh, trimEnd: trim.property("ADBE Vector Trim End"), trimStart: trim.property("ADBE Vector Trim Start") };
    }

    function addComp(name, durFrames, bgHex, folder) {
        var c = app.project.items.addComp(name, W, H, 1.0, durFrames / FPS, FPS);
        c.bgColor = rgb(bgHex || "#1B1B1B");
        c.motionBlur = true;
        c.shutterAngle = 172;
        c.shutterPhase = -86;
        c.motionBlurSamplesPerFrame = 8;
        if (folder) c.parentFolder = folder;
        return c;
    }

    function placePrecomp(master, pc, startF, endF, name) {
        var lyr = master.layers.add(pc);
        if (name) lyr.name = name;
        lyr.startTime = F(startF);
        lyr.inPoint = F(startF);
        lyr.outPoint = F(endF);
        return lyr;
    }

    function fitImage(comp, ftg, targetW, posXY, inF, outF, name) {
        var lyr = comp.layers.add(ftg);
        if (name) lyr.name = name;
        var s = (targetW / ftg.width) * 100.0;
        lyr.property("ADBE Transform Group").property("ADBE Scale").setValue([s, s]);
        lyr.property("ADBE Transform Group").property("ADBE Position").setValue(posXY);
        if (inF !== undefined) lyr.inPoint = F(inF);
        if (outF !== undefined) lyr.outPoint = F(outF);
        return lyr;
    }

    app.beginSuppressDialogs();
    try {
        log("START Build_R7.jsx (Smooth Graphs, Zero-Jitter Paper, Radial Vignette Blur, Impact Turbulence, Galway S07 & 15fps)");
        var fComps    = makeFolder("01_COMPS");
        var fScenes   = makeFolder("02_SCENES", fComps);
        var fPrecomps = makeFolder("03_PRECOMPS", fComps);
        var fPlates   = makeFolder("04_PLATES");
        var fCards    = makeFolder("S04_CARDS", fPlates);
        var fAudio    = makeFolder("05_AUDIO");
        var fShoot    = makeFolder("06_Studio", fPlates);

        var A = {};
        safeRun("import_assets", function () {
            var all = new Folder(PLATES).getFiles("*.png");
            A.cards = [];
            for (var k = 0; k < all.length; k++) {
                var itemName = all[k].name.split(".")[0];
                var isCard = itemName.indexOf("s04_card_") == 0;
                if (itemName == "Sheet_source" || itemName == "Aerial_source") continue;
                A[itemName] = importItem(all[k].fsName, isCard ? fCards : fPlates);
                if (isCard) A.cards[parseInt(itemName.slice(-2), 10) - 1] = A[itemName];
            }
            A.Combustion = importItem(PLATES + "/Combustion.mov", fShoot);
            A.Pressure   = importItem(PLATES + "/Pressure.mov", fShoot);
            A.audio      = importItem(AUDIO, fAudio);
        });

        var F_COND  = "Coolvetica-HeavyComp";
        var F_SERIF = "BodoniMT-BoldItalic";
        var F_COUNT = "Pragmatica-BoldItalic";
        var F_BOLD  = "HaasGrotDispTrial-75Bold";
        var F_MONO  = "Consolas";
        var F_UI    = "SegoeUI";
        var N = "#1D1C1D", Y = "#EAE818", R = "#DA173B", WHITE = "#F4F3F0";
        var mid = [540, 960], C = ParagraphJustification.CENTER_JUSTIFY;
        var seed = 24812;
        function random() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }

        function tr(l, n) { return l.property("ADBE Transform Group").property("ADBE " + n); }
        function frameK(p, v, e, h) {
            var t = [], a = [];
            for (var j = 0; j < v.length; j += 2) { t.push(F(v[j])); a.push(v[j + 1]); }
            setKeys(p, t, a, e, e, h);
        }
        function pos(l, x, e) { frameK(tr(l, "Position"), x, e); }
        function alpha(l, x, e) {
            if (typeof x == "number") tr(l, "Opacity").setValue(x);
            else frameK(tr(l, "Opacity"), x, e);
        }
        function rot(l, x, e) {
            if (typeof x == "number") tr(l, "Rotate Z").setValue(x);
            else frameK(tr(l, "Rotate Z"), x, e);
        }
        function size(l, x, e) {
            if (typeof x == "number") tr(l, "Scale").setValue([x, x]);
            else {
                var a = [];
                for (var k = 0; k < x.length; k += 2) a.push(x[k], x[k + 1] instanceof Array ? x[k + 1] : [x[k + 1], x[k + 1]]);
                frameK(tr(l, "Scale"), a, e);
            }
        }
        function point(l, p) { tr(l, "Anchor Point").setValue(p); return l; }
        function bind(l, rigL) { l.setParentWithJump(rigL); return l; }
        function rig(c, name, a) {
            var l = makeNull(c, name, false, 0, Math.round(c.duration * 30));
            point(l, a || mid);
            tr(l, "Position").setValue(mid);
            return l;
        }
        function blur(l, v) {
            if (typeof v === "number") addGaussBlur(l, v);
            else frameK(addGaussBlur(l, 0).property(1), v);
        }
        // Always stack ADBE Tile ABOVE directional blur to eliminate dark edge bleed!
        function direct(c, a, b, angle, v) {
            var l = addAdj(c, "Optical streak", a, b);
            addTile(l);
            frameK(addDirBlur(l, angle, 0).property(2), v);
            return l;
        }
        function lamp(c, a, b, ev) {
            var l = addAdj(c, "Stock exposure", a, b);
            frameK(addExposure(l, 0).property("ADBE Exposure2-0003"), ev);
            return l;
        }
        function txt(c, n, s, x, y, w, h, col, start, end, font, tracking) {
            var l = addTextLayer(c, n, s, font || F_COND, 120, col, tracking === undefined ? -8 : tracking, C, [x, y], start, end);
            var b = l.sourceRectAtTime(F(Math.min(start + 1, end - 1)), false);
            if (b.width > 0 && b.height > 0) tr(l, "Scale").setValue([100 * w / b.width, 100 * h / b.height]);
            return l;
        }
        function shadow(l, d, s, a) { addDropShadow(l, a || 170, 150, d, s); return l; }
        function crop(l, vertices, feather) {
            var m = l.property("ADBE Mask Parade").addProperty("Mask");
            var shape = new Shape();
            shape.vertices = vertices;
            shape.closed = true;
            m.property("ADBE Mask Shape").setValue(shape);
            if (feather) m.property("ADBE Mask Feather").setValue([feather, feather]);
            return m;
        }
        // True 4-point Bezier ellipse mask helper for smooth radial peripheral blur & vignette
        function addOvalMask(layer, cx, cy, rx, ry, inverted, featherXY) {
            var K = 0.55228475;
            var m = layer.property("ADBE Mask Parade").addProperty("ADBE Mask Atom");
            m.maskMode = MaskMode.ADD;
            m.inverted = !!inverted;
            var sh = new Shape();
            sh.vertices = [[cx, cy - ry], [cx + rx, cy], [cx, cy + ry], [cx - rx, cy]];
            sh.inTangents = [[-rx * K, 0], [0, -ry * K], [rx * K, 0], [0, ry * K]];
            sh.outTangents = [[rx * K, 0], [0, ry * K], [-rx * K, 0], [0, -ry * K]];
            sh.closed = true;
            m.property("ADBE Mask Shape").setValue(sh);
            if (featherXY) m.property("ADBE Mask Feather").setValue(featherXY);
            return m;
        }
        // Rock-steady archival paper backdrop (ZERO dizzy random jitter! Gentle smooth drift only!)
        function paper(c, a, b) {
            var l = fitImage(c, A["tex_paper_" + a], 1360, mid, 0, b, "Fiber / " + a);
            zoom(l, [0, 103.0, b, 105.0], 0, 0);
            pan(l, [0, [540, 960], b, [536, 954]], 0, 0);
            if (a == "dark") { addTint(l, "#151416", "#646364", 50); addExposure(l, -0.20); }
            return l;
        }
        function stroke(c, n, path, width, col, a, b, k) {
            var x = makeStrokePath(c, n, path, null, null, false, col, width, a, b);
            if (k) frameK(x.trimEnd, k);
            return x.layer;
        }
        function primitive(c, n, col, start, end) {
            var l = c.layers.addSolid(rgb(col), n, W, H, 1, c.duration);
            l.inPoint = F(start);
            l.outPoint = F(end);
            return l;
        }
        function wipe(l, k, dir, feather) {
            var eff = l.property("ADBE Effect Parade").addProperty("ADBE Linear Wipe");
            eff.property(2).setValue(dir || 270);
            eff.property(3).setValue(feather === undefined ? 6 : feather);
            frameK(eff.property(1), k);
        }
        function soften(l, k) {
            var e = l.property("ADBE Effect Parade").addProperty("ADBE Turbulent Displace");
            try { e.property(2).setValue(k); e.property(3).setValue(46); e.property(6).expression = "time*112"; } catch (ex) {}
        }
        function effectImage(c, file, name, x, y, a, b, scaleVal, rigParent, additive) {
            var l = fitImage(c, file, file.width, [x, y], a, b, name);
            if (rigParent) bind(l, rigParent);
            size(l, scaleVal);
            if (additive) l.blendingMode = BlendingMode.SCREEN;
            return l;
        }
        function matteFX(c, file, label, parent, x, y, w, t, end, mb) {
            var fx = fitImage(c, file, w, [x, y], t, end, label);
            fx.startTime = F(t);
            fx.inPoint = F(t);
            fx.outPoint = F(end);
            point(fx, [416, 429.24]);
            bind(fx, parent);
            if (mb) fx.motionBlur = true;
            return fx;
        }
        function comp(name, b, col) { return addComp(name, b, col || N, fScenes); }

        // =========================================================================
        // SC01 (0..115): Lower Manhattan 3D-feel Dive-Out, L->R Airliner, Impact Shake,
        //                Photoreal Fire + Billowing Smoke, Clean Upward Crane Exit
        // =========================================================================
        var sc01a = comp("SC01  Lower Manhattan / R7 turbulence & VFX", 115, "#234C70");
        safeRun("SC01_R7", function () {
            var c = sc01a;
            var shakeNull = rig(c, "Impact / damped cinema thump", mid);
            // Controlled, non-dizzy low-frequency damped impact jolt at 15fps (paired with real Turbulent Displace!)
            tr(shakeNull, "Position").expression =
                "posterizeTime(15); var t0 = 40/30; if (time < t0 || time > 58/30) { value; } else { var d = time - t0; var a = 11 * Math.exp(-d * 6.8); [value[0] + Math.sin(d * 26) * a, value[1] + Math.cos(d * 22) * a]; }";
            var cam = rig(c, "Orbit / long lens", [778, 500]);
            bind(cam, shakeNull);

            // Deep cyan-blue storm sky matching REF f0002..f0037
            var sky = fitImage(c, A.s01_storm_sky_r3, 1740, mid, 0, 115, "High atmosphere");
            addTile(sky);
            addTint(sky, "#0E3A5C", "#C8F3FF", 62);
            addExposure(sky, 0.24);
            pan(sky, [0, [420, 1190], 20, [535, 1020], 34, [640, 980], 50, [545, 910], 95, [510, 1030], 114, [535, 1340]], 1.2, 1.3);

            // Real photographic Lower Manhattan + Twin Towers plate + REAL IMPACT TURBULENCE WARP!
            var city = fitImage(c, A.Skyline, 1536, [768, 512], 0, 115, "Manhattan / photographic plate");
            bind(city, cam);
            var cityTile = addTile(city);
            cityTile.property("ADBE Tile-0004").setValue(135);
            cityTile.property("ADBE Tile-0005").setValue(152);
            var cityTurb = city.property("ADBE Effect Parade").addProperty("ADBE Turbulent Displace");
            try {
                // Large-wavelength structural shockwave buckle on impact (matching REF f0042..f0052 without noodle waves!)
                frameK(cityTurb.property(2), [39, 0, 41, 24, 44, 15, 48, 6, 54, 0], 74);
                cityTurb.property(3).setValue(175);
                cityTurb.property(5).setValue(1.5);
                cityTurb.property(6).expression = "posterizeTime(15); time * 320;";
            } catch (e) { log("WARN cityTurb: " + e.toString()); }
            alpha(city, [0, 0, 6, 30, 10, 100, 102, 100, 106, 85, 109, 25, 111, 0]);
            addTint(city, "#112C45", "#E9FDFF", 26);
            addExposure(city, 0.08);
            city.motionBlur = true;

            function title(n, s, x, y, w, h, col, a, b) {
                var l = txt(c, n, s, x, y, w, h, col, a, b, F_COND, -3);
                bind(l, cam);
                shadow(l, 10, 16, 205);
                if (col == R) addGlow(l, 0.42, 18, 0.42);
                l.motionBlur = true;
                alpha(l, [a, 0, a + 3, 100, b - 4, 100, b, 0]);
                pan(l, [a, [x - 8, y + 14], a + 4, [x, y], b - 4, [x, y], b, [x + 8, y - 14]], 0.4, 0.8);
                return l;
            }
            // Nudged slightly left so f0028 & f0037 stay inside frame just like REF!
            title("1 The",       "THE",       682, 149,  68, 49, WHITE, 10, 75);
            title("2 Deadliest", "DEADLIEST", 818, 149, 192, 49, WHITE, 18, 70);
            title("3 Lockup",    "TER*ORIST", 686, 208, 160, 48, R,     23, 68);
            title("4 Lockup",    "AT*ACK",    848, 208, 146, 48, R,     33, 65);

            // Photorealistic white twin-jet L->R flying into North Tower (clearly visible on left at f0028!)
            var plane = fitImage(c, A.s01_airliner_r3, 192, [8, 462], 23, 42, "Airliner / approach");
            bind(plane, cam);
            pan(plane, [23, [8, 462], 28, [225, 459], 35, [455, 453], 42, [694, 448]], 1.0, 1.38);
            rot(plane, -1);
            tr(plane, "Scale").setValue([16.8, 13.4]);
            shadow(plane, 3, 4, 150);
            plane.motionBlur = true;

            // Subtle facade stress fractures + charred impact cavity + tumbling debris
            var scar = makeRectShape(c, "Damage / burn", 112, 116, 0, "#17191D", [696, 449], 45, 115);
            bind(scar, cam);
            soften(scar, 12);
            crop(scar, [[-55, -34], [-22, -64], [12, -35], [49, -39], [56, -15], [50, 40], [26, 31], [16, 54], [-22, 45], [-51, 56]], 5);
            alpha(scar, [45, 0, 60, 84, 86, 94]);
            size(scar, [45, 14, 58, 94, 83, 98, 99, 114]);

            var cracks = makeNull(c, "Facade fracture coordinates", false, 46, 115);
            bind(cracks, cam);
            for (var j = 0; j < 11; j++) {
                var pt = [[692, 447]], x = 692, y = 447, angle = 2 * Math.PI * j / 11;
                for (var h = 0; h < 10; h++) {
                    x = Math.min(754, Math.max(638, x + Math.cos(angle) * (3 + random() * 5) + (random() - 0.5) * 18));
                    y = Math.max(345, y + Math.sin(angle) * (7 + random() * 9) + (random() - 0.5) * 14);
                    pt.push([x, y]);
                }
                var tCr = 45 + Math.round(random() * 8);
                var cr = stroke(c, "Stress line " + j, pt, 0.85 + random() * 0.85, "#1C1E26", tCr, 115, [tCr, 0, tCr + 18, 100]);
                bind(cr, cracks);
                alpha(cr, 62);
            }
            for (var j2 = 0; j2 < 52; j2++) {
                var st2 = 44 + Math.floor(random() * 22), side = random() < 0.54 ? -1 : 1;
                var r2 = 1.4 + Math.pow(random(), 2) * 5.5, dx2 = side * (36 + random() * 124);
                var x2 = 690 + side * (random() * 44), y2 = 418 + random() * 68, vy2 = -95 + random() * 140;
                var l2 = fitImage(c, A.Skyline, 1536, [x2, y2], st2, 115, "Ejecta / " + j2);
                point(l2, [x2, y2]);
                bind(l2, cam);
                crop(l2, [[x2 - r2 * 0.8, y2 - r2], [x2 + r2 * 0.6, y2 - r2 * 0.2], [x2 + r2 * 0.3, y2 + r2 * 1.3], [x2 - r2, y2 + 0.3 * r2]]);
                pan(l2, [st2, [x2, y2], st2 + 9, [x2 + dx2 * 0.62, y2 + vy2 * 0.68], st2 + 21, [x2 + dx2, y2 + vy2 + 68], st2 + 42, [x2 + dx2 * 1.35, y2 + vy2 + 440]], 1.5, 1.4);
                track(tr(l2, "Rotate Z"), [st2, 0, st2 + 38, side * (170 + random() * 400)], 1.2, 0.7);
                alpha(l2, [st2, 92, st2 + 24, 92, st2 + 42, 0]);
                l2.motionBlur = true;
                addExposure(l2, j2 % 8 == 0 ? 0.35 : -3.6);
            }

            // UPGRADED VOLUMETRIC FIRE + MID-TOWER COLLAPSE SMOKE (focused on North Tower, cracked roofline exposed!)
            var fireCore = effectImage(c, A.s01_fireball_r3, "Photoreal Fireball / Screen", 688, 449, 41, 66, [41, 5, 44, 21, 52, 26, 60, 20, 66, 12], cam, true);
            alpha(fireCore, [41, 0, 43, 100, 52, 96, 59, 52, 66, 0]);
            rot(fireCore, [41, -8, 66, 26]);
            addGlow(fireCore, 0.45, 22, 0.55);

            var combustion = matteFX(c, A.Combustion, "Fire volume / secondary", cam, 690, 449, 240, 42, 80, true);
            alpha(combustion, [42, 0, 45, 52, 56, 44, 72, 20, 80, 0]);

            // Feathered mid-tower billowing smoke clouds (zero hard straight crop edges, upper cracked facade stays visible!)
            var smk1 = effectImage(c, A.s01_smoke_r3, "Smoke Plume / primary", 690, 462, 46, 115, [46, 10, 58, 26, 76, 36, 98, 44, 114, 52], cam, false);
            crop(smk1, [[140, 140], [880, 140], [880, 880], [140, 880]], 90);
            alpha(smk1, [46, 0, 54, 84, 72, 94, 104, 88, 114, 65]);
            pan(smk1, [46, [690, 462], 76, [660, 496], 114, [635, 526]], 0.6, 0.8);
            rot(smk1, [46, -10, 114, -22]);
            addExposure(smk1, -0.30);

            var smk2 = effectImage(c, A.s01_smoke_r3, "Smoke Plume / lower collapse", 696, 524, 74, 115, [74, 12, 88, 34, 102, 48, 114, 58], cam, false);
            crop(smk2, [[140, 140], [880, 140], [880, 880], [140, 880]], 90);
            alpha(smk2, [74, 0, 82, 86, 96, 94, 114, 86]);
            pan(smk2, [74, [696, 515], 95, [688, 575], 114, [684, 635]], 0.6, 1.1);
            rot(smk2, [74, 14, 114, 28]);
            addExposure(smk2, -0.18);

            var pressure = matteFX(c, A.Pressure, "Dust cloud / subtle base", cam, 696, 540, 320, 82, 114, true);
            alpha(pressure, [82, 0, 88, 44, 104, 52, 114, 28]);

            // Controlled tight warm reflection spill (NO giant white washout!)
            var spill = makeRectShape(c, "Local fire reflection", 125, 115, 55, "#FF8A2B", [696, 448], 41, 60);
            bind(spill, cam);
            spill.blendingMode = BlendingMode.ADD;
            blur(spill, 48);
            alpha(spill, [41, 0, 44, 26, 50, 14, 60, 0]);

            // Camera reaches left framing by f0027 so airliner is clearly visible on left at f0028 and titles stay sharp!
            pan(cam, [
                0,   [455, 3480],
                13,  [546, 1165],
                19,  [585, 1005],
                25,  [960, 956],
                28,  [1110, 946],
                34,  [1090, 944],
                38,  [985, 946],
                45,  [578, 962],
                52,  [544, 974],
                66,  [566, 1018],
                82,  [605, 1074],
                96,  [596, 1135],
                104, [572, 1460],
                109, [548, 2240],
                114, [540, 3180]
            ], 1.78, 1.45);
            zoom(cam, [0, 315, 13, 210, 24, 174, 36, 170, 49, 182, 66, 204, 86, 238, 102, 254, 114, 272], 1.25, 0.95);
            track(tr(cam, "Rotate Z"), [0, -34, 12, -12, 22, -0.7, 33, 1.4, 45, -2.2, 56, 1.6, 70, -2.4, 86, -0.6, 100, 1.4, 114, 3.2], 0.9, 0.65);

            // Foreground backlit cyan-blue cloud opening curtain (f0000..f0012)
            var v = effectImage(c, A.s01_clouds_fg_r3, "Mist / parallax", 520, 960, 0, 115, [0, 220, 20, 124, 85, 152, 114, 198], null, true);
            addTint(v, "#0C3658", "#AEE6FF", 45);
            alpha(v, [0, 74, 11, 42, 24, 16, 55, 12, 87, 10, 103, 24, 114, 42]);
            pan(v, [0, [844, 1450], 19, [530, 905], 55, [521, 869], 94, [480, 844], 114, [503, 1290]], 1.2, 1.2);

            var skyCover = fitImage(c, A.s01_storm_sky_r3, 1580, mid, 0, 13, "Cloud opening");
            addTint(skyCover, "#0A3A64", "#8BD2F8", 68);
            addExposure(skyCover, -0.18);
            alpha(skyCover, [0, 100, 5, 86, 8, 36, 13, 0]);
            pan(skyCover, [0, [382, 1310], 13, [596, 710]], 1.1, 1.2);
            blur(skyCover, 18);

            var topMist = fitImage(c, A.s01_storm_sky_r3, 1520, [540, 975], 103, 115, "Sky / last pass");
            crop(topMist, [[-160, -350], [1500, -350], [1500, 2370], [-160, 2370]], 155);
            addTint(topMist, "#0E2D4A", "#AEDCF6", 45);
            addExposure(topMist, -0.35);
            alpha(topMist, [103, 0, 108, 86, 111, 100, 114, 100]);
            blur(topMist, 10);

            // 9-frame ramped crimson impact flash + radial zoom shockwave!
            var red = addAdj(c, "Impact / red flash", 39, 50);
            addTint(red, "#4A0510", "#FFE5E2", 100);
            var fillR = primitive(c, "Impact / print burn", "#DF0028", 39, 50);
            fillR.blendingMode = BlendingMode.OVERLAY;
            alpha(fillR, [39, 0, 41, 74, 43, 58, 46, 24, 50, 0]);
            alpha(red,   [39, 0, 41, 96, 43, 74, 46, 32, 50, 0]);
            lamp(c, 39, 52, [39, 0, 41, 0.82, 45, 0.34, 51, 0]);

            // Radial fast blur + optics pulse + LOCALIZED HEAT/SHOCKWAVE TURBULENCE on impact f0040..f0070!
            var shockAdj = addAdj(c, "Impact / radial shockwave", 39, 48);
            addTile(shockAdj);
            var rfb = shockAdj.property("ADBE Effect Parade").addProperty("CC Radial Fast Blur");
            try {
                rfb.property(3).setValue(1); // Standard zoom
                frameK(rfb.property(2), [39, 0, 41, 30, 44, 12, 48, 0], 72);
            } catch (e) {}
            var opt = shockAdj.property("ADBE Effect Parade").addProperty("ADBE Optics Compensation");
            try {
                opt.property(2).setValue(1); // Reverse lens
                frameK(opt.property(1), [39, 0, 41, 42, 45, 12, 48, 0], 72);
            } catch (e) {}

            var turbAdj = addAdj(c, "Impact / localized shockwave turbulence", 39, 60);
            addTile(turbAdj);
            addOvalMask(turbAdj, 495, 865, 290, 350, false, [135, 135]);
            var impTurb = turbAdj.property("ADBE Effect Parade").addProperty("ADBE Turbulent Displace");
            try {
                frameK(impTurb.property(2), [39, 0, 41, 18, 45, 10, 52, 3, 59, 0], 74);
                impTurb.property(3).setValue(145);
                impTurb.property(5).setValue(1.4);
                impTurb.property(6).expression = "posterizeTime(15); time * 360;";
            } catch (e) { log("WARN impTurb: " + e.toString()); }

            direct(c, 0, 15, -28, [0, 118, 6, 52, 14, 0]);
            direct(c, 19, 47, 90, [19, 0, 23, 28, 26, 3, 36, 3, 41, 42, 46, 0]);
            direct(c, 40, 50, 0, [40, 0, 42, 24, 46, 6, 49, 0]);
            direct(c, 100, 115, 0, [100, 0, 109, 56, 114, 34]);
            var finish = addAdj(c, "Optical focus", 0, 115);
            blur(finish, [0, 30, 11, 2.5, 20, 1.2, 28, 1.6, 37, 1.2, 42, 4.5, 49, 1.0, 99, 1.2, 107, 16, 113, 9]);
        });

        // =========================================================================
        // SC02 (115..150): Warm Golden Clouds + Glowing 9/11 ATTACK + WhipOut DOWN
        // =========================================================================
        var sc02 = comp("SC02  Warm front / R6 title", 35, "#241914");
        safeRun("SC02_R6", function () {
            var c = sc02;
            var b = fitImage(c, A.s02_warm_clouds, 1720, mid, 0, 35, "Thunder cloud");
            addTile(b);
            pan(b, [0, [449, 690], 8, [485, 895], 19, [546, 994], 28, [616, 1086], 35, [652, 1490]], 1.65, 1.75);
            zoom(b, [0, 156, 22, 130, 35, 150], 1.15, 1.55);
            // Faster warm shift so f0122 is already sepia-warm like REF!
            var bridge = fitImage(c, A.s01_storm_sky_r3, 1500, [540, 975], 0, 8, "Sky / carry over");
            addTint(bridge, "#0E2D4A", "#AEDCF6", 45);
            addExposure(bridge, -0.35);
            alpha(bridge, [0, 100, 3, 55, 7, 0]);
            pan(bridge, [0, [540, 975], 8, [554, 1460]], 0.9, 1.3);
            blur(bridge, [0, 8, 7, 18]);

            addTint(b, "#211610", "#FFD39A", 48);
            addExposure(b, 0.22);
            var tCool = addTint(b, "#0C192B", "#C2ECFF", 100);
            frameK(tCool.property(3), [0, 72, 6, 14, 11, 0]);
            soften(b, 48);

            // Glowing pink-red 9/11 falling cleanly from high y~520 with soft bloom!
            var a = txt(c, "9/11", "9/11", 421, 858, 168, 92, "#EC2548", 3, 35);
            var d = txt(c, "Attack", "ATTACK", 624, 858, 264, 92, WHITE, 8, 35);
            shadow(a, 14, 22, 180);
            shadow(d, 14, 22, 180);
            addGlow(a, 0.34, 26, 0.85);
            addGlow(d, 0.55, 16, 0.32);
            pan(a, [3, [419, 390], 9, [421, 745], 17, [421, 848], 26, [421, 902], 35, [421, 1340]], 1.75, 1.85);
            pan(d, [8, [637, 520], 13, [637, 795], 17, [637, 848], 26, [637, 902], 35, [637, 1340]], 1.65, 1.85);
            alpha(a, [3, 0, 7, 100]);
            alpha(d, [8, 0, 12, 100]);
            a.motionBlur = d.motionBlur = true;

            var u = stroke(c, "Rule", [[338, 920], [742, 920]], 7.5, "#EC2548", 10, 35, [10, 0, 24, 100]);
            addGlow(u, 0.36, 18, 0.55);
            pan(u, [10, [0, -145], 17, [0, -4], 26, [0, 50], 35, [0, 488]], 1.5, 1.85);
            u.motionBlur = true;

            var wh = addAdj(c, "Passing cloud", 0, 35);
            blur(wh, [0, 14, 6, 1, 26, 0, 34, 18]);
            direct(c, 25, 35, 0, [25, 0, 31, 48, 35, 120]);
        });

        // =========================================================================
        // SC03 (150..240) & SC04 (240..320): Continuous Paper Camera + Pre-Frame Drop
        //                                    + Center-Out 19 Cards + Violent WhipOut LEFT
        // =========================================================================
        var sc03 = comp("SC03  Date / R6 graphite", 90, "#DCDCDC");
        var sc04 = comp("SC04  Contact sheet / R6", 80, "#DCDCDC");
        safeRun("SC03_SC04_R6", function () {
            var c = sc03;
            paper(c, "light", 90);
            var date = rig(c, "Overshoot / date");
            var letters = "11 SEPT. 2001", x = 325;
            var widths = [24, 24, 24, 38, 32, 34, 32, 12, 24, 34, 33, 33, 25];
            // Exact REF cadence: "1" visible high at f0161 (local 11), "11 SEPT. 20" at f0195 (local 45)!
            for (var j = 0; j < letters.length; j++) {
                var start = 10 + Math.floor(j * 3.55);
                if (letters[j] != " ") {
                    var tL = txt(c, "Ink " + j, letters[j], x + widths[j] / 2, letters[j] == "." ? 987 : 960, widths[j] - 3, letters[j] == "." ? 11 : 80, "#1D1B1A", start, 90);
                    bind(tL, date);
                    alpha(tL, [start, 45, start + 2, 100]);
                }
                x += widths[j] + 3;
            }
            var arr = [];
            for (var j2 = 0; j2 <= 100; j2++) {
                var a2 = 0.46 - j2 * 0.068;
                arr.push([540 + 251 * Math.cos(a2) + random() * 4, 956 + 73 * Math.sin(a2) + 5 * Math.sin(2 * a2) + random() * 5]);
            }
            var oval = stroke(c, "Highlighter / dry oval", arr, 9, "#E6DF0B", 20, 90, [22, 0, 40, 86, 44, 100]);
            bind(oval, date);
            soften(oval, 2.5);
            // Starts higher at f0161 (local 11 -> y=365) then settles cleanly & whips down cleanly at f0236 (local 86 -> y=1320)!
            pan(date, [10, [532, 340], 20, [539, 680], 36, [540, 868], 52, [540, 938], 71, [540, 1015], 82, [540, 1140], 86, [540, 1345], 90, [540, 1740]], 1.65, 1.85);
            rot(date, [10, -2.5, 58, 0, 89, -1]);
            size(date, [10, 100, 31, 103, 72, 102, 89, 100]);
            direct(c, 0, 10, 0, [0, 72, 5, 28, 10, 0]);
            direct(c, 81, 90, 0, [81, 0, 89, 52]);

            // SC04: Center-out card expansion + exact f0243 top-center drop + high-velocity WhipOut LEFT!
            c = sc04;
            paper(c, "light", 80);
            var last = placePrecomp(c, sc03, -89, 5, "Date / carry");
            last.inPoint = 0;
            last.timeRemapEnabled = true;
            last.property("ADBE Time Remapping").expression = "89/30";
            last.outPoint = F(6);
            pan(last, [0, [540, 1055], 5, [540, 1660]], 1.4, 1.6);

            var board = rig(c, "Pull back and whip");
            // Center-out arrival order (card #2 top-center arrives at local 1 = f0241, then expands outward!)
            var order = [2, 7, 6, 8, 1, 3, 12, 11, 13, 0, 4, 5, 9, 10, 14, 16, 17, 15, 18];
            var rank = [];
            for (var oi = 0; oi < order.length; oi++) rank[order[oi]] = oi;

            var clip = [
                [[121, 318], [194, 320], [201, 434], [110, 445]],
                [[196, 336], [301, 327], [311, 449], [221, 465]],
                [[304, 332], [377, 342], [388, 439], [315, 447]],
                [[389, 341], [497, 334], [488, 446], [394, 437]],
                [[502, 329], [612, 326], [598, 447], [498, 439]]
            ];
            for (var j3 = 0; j3 < 19; j3++) {
                var r3 = Math.floor(j3 / 5), col3 = j3 % 5;
                var at = 1 + Math.floor(rank[j3] * 0.95);
                var cx = 540 + (col3 - (r3 == 3 ? 1.5 : 2)) * 179 + (random() - 0.5) * 16;
                var cy = 746 + 211 * r3 + random() * 14;
                var l3;
                if (j3 >= 10 && j3 <= 14) {
                    var seg = [], mx = 0, my = 0;
                    for (var idx = 0; idx < 4; idx++) {
                        var sx = clip[j3 - 10][idx][0] * 1.5;
                        var sy = clip[j3 - 10][idx][1] * 1.5 + 570;
                        seg.push([sx, sy]);
                        mx += sx * 0.25;
                        my += sy * 0.25;
                    }
                    l3 = fitImage(c, A.Cards, 1080, [cx, cy], at, 80, "Photograph " + (j3 + 1) + " / clean mask");
                    crop(l3, seg);
                    point(l3, [mx, my]);
                    size(l3, [130, 113, 131, 114, 109][j3 - 10]);
                } else {
                    l3 = fitImage(c, A.cards[j3], 165 + random() * 13, [cx, cy], at, 80, "Photograph " + (j3 + 1));
                }
                bind(l3, board);
                // Clean non-dizzy tactile 10fps editorial collage pop-in (smooth ExpoOut vertical settle, subtle tilt, zero wobble!)
                var tilt = (random() - 0.5) * 7.0;
                rot(l3, tilt);
                setGalwayExpoOut(tr(l3, "Position"), F(at), F(at + 6), [cx, cy + 28], [cx, cy]);
                setKeys(tr(l3, "Opacity"), [F(at), F(at + 3)], [0, 100], 70, 70);
                l3.motionBlur = false;
            }
            var brush = fitImage(c, A.s04_yellow_brush, 692, [546, 407], 19, 80, "Acrylic highlight");
            bind(brush, board);
            var yellowFill = brush.property("ADBE Effect Parade").addProperty("ADBE Fill");
            yellowFill.property("ADBE Fill-0002").setValue(rgb("#F3E910"));
            tr(brush, "Scale").setValue([92, 123]);
            soften(brush, 8);
            wipe(brush, [19, 100, 28, 0], 270);

            var h0 = txt(c, "Number",      "19",        344, 364,  78, 87, "#24201A", 13, 80);
            var h1 = txt(c, "Headline 01", "AL-QA*DA",  589, 364, 371, 87, "#24201A", 21, 80);
            var h2 = txt(c, "Headline 02", "HIJAC*ERS", 530, 464, 427, 87, "#24201A", 29, 80);
            bind(h0, board); bind(h1, board); bind(h2, board);
            setGalwayExpoOut(tr(h0, "Position"), F(13), F(19), [344, 392], [344, 364]);
            setGalwayExpoOut(tr(h1, "Position"), F(21), F(27), [589, 392], [589, 364]);
            setGalwayExpoOut(tr(h2, "Position"), F(29), F(35), [530, 492], [530, 464]);

            // Calm rock-steady board framing (zero dizzy wobble!) -> clean WhipOut LEFT on f0317..319!
            pan(board, [
                0,  [540, 120],
                10, [540, 685],
                20, [540, 904],
                38, [540, 962],
                58, [536, 956],
                68, [478, 940],
                74, [315, 916],
                77, [120, 902],
                80, [-680, 885]
            ], 0.4, 2.25);
            zoom(board, [0, 146, 12, 70, 23, 92, 37, 100, 66, 103, 80, 108], 1.15, 1.25);
            rot(board, [0, -0.8, 35, 0.2, 68, -0.2, 79, 0.6], 72);
            direct(c, 0, 13, 0, [0, 48, 6, 20, 12, 0]);
            direct(c, 73, 80, 90, [73, 0, 77, 24, 80, 128]);
        });

        // =========================================================================
        // SC05 (320..580): Real Esri Satellite Map + Silky Arc-Smoothed Camera +
        //                  Feathered Tilt-Shift DOF + Blazing Fire + Plane-on-PiP3
        // =========================================================================
        var sc05 = comp("SC05  Four flights / R6 satellite", 260, "#1D1C1D");
        safeRun("SC05_R6", function () {
            var c = sc05;
            var cam = rig(c, "Northeast / tracking", [1968, 956]);
            var map = fitImage(c, A.s05_eastcoast_map_r3, 3200, [1600, 1200], 0, 260, "Satellite mosaic");
            bind(map, cam);
            addTile(map);
            addExposure(map, -0.28);

            var mc = {
                "Boston": [2774, 352], "New York": [1968, 956], "WTC": [1965, 956],
                "Newark": [1922, 947], "Dulles": [1024, 1585], "Washington": [1139, 1601],
                "Pentagon": [1133, 1613], "Flight93": [628, 1194]
            };

            function smoothLine(pts) {
                var p = [], end = pts.length - 1;
                for (var k = 0; k < end; k++) {
                    for (var m = 0; m < 12; m++) {
                        var t = m / 12, t2 = t * t, t3 = t2 * t, q = [];
                        for (var f = 0; f < 2; f++) {
                            var a = pts[Math.max(0, k - 1)][f], b = pts[k][f], d = pts[k + 1][f], e = pts[Math.min(end, k + 2)][f];
                            q[f] = 0.5 * ((2 * b) + (-a + d) * t + (2 * a - 5 * b + 4 * d - e) * t2 + (-a + 3 * b - 3 * d + e) * t3);
                        }
                        p.push(q);
                    }
                }
                p.push(pts[end]);
                return p;
            }

            function jet(index, points, a, b) {
                var path = smoothLine(points);
                var l = stroke(c, "Route / " + index, path, 2.4, "#ECE034", 0, 260);
                addGlow(l, 0.50, 10, 0.35);
                bind(l, cam);
                alpha(l, 96);
                var jLyr = fitImage(c, A.s05_plane_top, 104, points[0], a, b, "Flight / " + index);
                bind(jLyr, cam);
                alpha(jLyr, [a, 0, a + 3, 94, b - 2, 96, b, 0]);
                var ps = [], rs = [], dir, prev = 0, dist = [0], total = 0;
                for (var k = 1; k < path.length; k++) {
                    total += Math.sqrt(Math.pow(path[k][0] - path[k - 1][0], 2) + Math.pow(path[k][1] - path[k - 1][1], 2));
                    dist.push(total);
                }
                for (var k2 = a; k2 <= b; k2++) {
                    var d2 = (k2 - a) / (b - a) * total, jj = 0;
                    while (jj < path.length - 2 && dist[jj + 1] < d2) jj++;
                    var p0 = path[jj], q0 = path[jj + 1], t0 = (d2 - dist[jj]) / Math.max(0.001, dist[jj + 1] - dist[jj]);
                    dir = Math.atan2(q0[1] - p0[1], q0[0] - p0[0]) * 180 / Math.PI + 90;
                    while (dir - prev > 180) dir -= 360;
                    while (dir - prev < -180) dir += 360;
                    prev = dir;
                    ps.push(k2, [p0[0] + (q0[0] - p0[0]) * t0, p0[1] + (q0[1] - p0[1]) * t0]);
                    rs.push(k2, dir);
                }
                pos(jLyr, ps);
                rot(jLyr, rs);
                shadow(jLyr, 5, 6, 205);
                jLyr.motionBlur = true;
            }

            jet(1, [[2774, 352], [2461, 341], [2194, 230], [2081, 260], [2064, 548], [2054, 799], [1965, 956]], 20, 66);
            jet(2, [[2774, 352], [2538, 421], [2310, 558], [2122, 712], [1881, 858], [1896, 996], [1965, 956]], 24, 68);
            jet(3, [[1024, 1585], [850, 1581], [696, 1681], [835, 1717], [1133, 1613]], 86, 114);
            jet(4, [[1922, 947], [1650, 978], [1340, 968], [971, 951], [730, 986], [601, 1080], [628, 1194]], 130, 179);

            var pins = ["Boston", "New York", "Newark", "Dulles", "Pentagon", "Flight93"];
            for (var jp = 0; jp < pins.length; jp++) {
                var pSh = makeRectShape(c, pins[jp], 14, 14, 8, jp == 2 || jp == 3 ? WHITE : Y, mc[pins[jp]], 0, 260);
                bind(pSh, cam);
            }

            // Fixed Pentagon PiP offset (+166px clean margin, zero clipping!) + Earlier Flight 93 blast blazing by f0505!
            var inset = [
                [1965, 956,  65,  56, A.s05_pip_01, 176,   2],
                [1133, 1613, 112, 103, A.s05_pip_02, 166,   6],
                [628,  1194, 178, 171, A.s05_pip_03,  56, -124]
            ];
            for (var ji = 0; ji < 3; ji++) {
                var inp = inset[ji], s = inp[2], t = inp[3], ix = inp[0] + inp[5], iy = inp[1] + inp[6];
                var grp = makeNull(c, "Fold / image " + ji, false, t, 260);
                bind(grp, cam);
                pan(grp, [t, [ix + 24, iy + 30], t + 9, [ix, iy]], 0.4, 0.1);
                size(grp, [t, 50, t + 8, 106, t + 13, 100], 36);
                var edge = makeRectShape(c, "Snapshot / border " + ji, 204, 232, 0, WHITE, [0, 0], t, 260);
                bind(edge, grp);
                shadow(edge, 10, 14, 145);
                var img = fitImage(c, inp[4], 194, [0, 0], t, 260);
                bind(img, grp);
                tr(img, "Scale").setValue([44.0, 50.6]);
                wipe(edge, [t, 100, t + 7, 0], 45);
                wipe(img,  [t, 100, t + 7, 0], 45);
                if (ji == 0) {
                    var smF = effectImage(c, A.s01_fireball_r3, "Photo / fire", -5, -14, t, 195, 11, grp, true);
                    wipe(smF, [t, 100, t + 7, 0], 45);
                    var smS = effectImage(c, A.s01_smoke_r3, "Photo / smoke", -16, -48, t, 195, 13, grp, false);
                    wipe(smS, [t, 100, t + 7, 0], 45);
                }
                if (ji == 2) {
                    // Crisp white crashed-plane icon overlaid on Shanksville meadow PiP (matching REF f0505..f0566!)
                    var pIcon = fitImage(c, A.s05_plane_top, 46, [-6, 12], t + 4, 260, "PiP3 / plane marker");
                    bind(pIcon, grp);
                    rot(pIcon, 142);
                    shadow(pIcon, 3, 5, 185);
                }

                // Bigger, blazing longer-burning volumetric fire + dark smoke stain!
                var fire = effectImage(c, A.s01_fireball_r3, "Volumetric Blast " + ji, inp[0], inp[1], s, s + 44, [s, 4, s + 6, 26, s + 18, 34, s + 36, 38, s + 44, 28], cam, true);
                alpha(fire, [s, 0, s + 4, 100, s + 20, 96, s + 34, 48, s + 44, 0]);
                rot(fire, [s, -12, s + 44, 42]);
                addGlow(fire, 0.45, 28, 0.70);

                var soot = effectImage(c, A.s01_smoke_r3, "Smoke stain " + ji, inp[0], inp[1], s + 10, s + 64, [s + 10, 9, s + 28, 25, s + 60, 32], cam, false);
                alpha(soot, [s + 10, 0, s + 22, 74, s + 60, 0]);
                rot(soot, 22);
            }

            // CLEAN 14-WAYPOINT BEZIER CAMERA CHOREOGRAPHY (replaces 33 jittery stops! Open velocity into/out of cuts!)
            var wp = [
                [0,   1460, 1180, 106],
                [8,   2160,  820, 104],
                [24,  2480,  495, 148],
                [42,  2310,  535, 162],
                [60,  2015,  845, 160],
                [74,  1965,  960, 146],
                [86,  1480, 1210, 126],
                [104, 1110, 1555, 158],
                [128, 1125, 1550, 166],
                [146, 1260, 1170, 152],
                [168,  860, 1185, 164],
                [190,  660, 1165, 168],
                [238,  645, 1135, 198],
                [259,  710, 1520, 226]
            ];
            var wAnc = [], wZ = [];
            for (var wi = 0; wi < wp.length; wi++) {
                wAnc.push(wp[wi][0], [wp[wi][1], wp[wi][2]]);
                wZ.push(wp[wi][0], wp[wi][3]);
            }
            track(tr(cam, "Anchor Point"), wAnc, 1.85, 1.95);
            zoom(cam, wZ, 1.2, 1.4);

            // Subtle tilt-shift top/bottom focus band (harmonized with Main radial peripheral vignette blur!)
            var dofAdj = addAdj(c, "Map_TiltShift_DOF", 0, 260);
            var gb = addGaussBlur(dofAdj, 7);
            var dm = dofAdj.property("ADBE Mask Parade").addProperty("ADBE Mask Atom");
            dm.maskMode = MaskMode.ADD;
            dm.inverted = true;
            var dsh = new Shape();
            dsh.vertices = [[-60, 460], [W + 60, 460], [W + 60, 1420], [-60, 1420]];
            dsh.closed = true;
            dm.property("ADBE Mask Shape").setValue(dsh);
            dm.property("ADBE Mask Feather").setValue([0, 220]);

            direct(c, 0, 11, 88, [0, 122, 5, 36, 10, 0]);
            direct(c, 78, 96, 56, [78, 0, 86, 28, 95, 0]);
            direct(c, 245, 260, 0, [245, 0, 255, 32, 259, 98]);
        });

        // =========================================================================
        // SC06 (580..652): Counter + Exact f0594 Blue Flash + Exact f0650 Split Exit!
        // =========================================================================
        var sc06 = comp("SC06  Counter / R6 impact", 72, "#161616");
        safeRun("SC06_R6", function () {
            var c = sc06;
            paper(c, "dark", 72);
            fitImage(c, A.tex_paper_light, 1400, mid, 10, 15, "White flash");

            var rigA = rig(c, "Counter camera");
            var a = txt(c, "Nearly",     "Nearly",       540,  872, 162, 49, WHITE, 12, 72, F_SERIF);
            var b = txt(c, "Death toll", "3000+",        540,  954, 318, 82, Y,      6, 72, F_COUNT);
            var d = txt(c, "Outcome",    "people di*d.", 540, 1040, 258, 52, WHITE, 27, 72, F_SERIF);
            bind(a, rigA); bind(b, rigA); bind(d, rigA);

            alpha(a, [16, 0, 23, 100, 70, 100, 72, 0]);
            alpha(d, [27, 0, 37, 100, 70, 100, 72, 0]);
            // 3000+ shoots out BEFORE f0650 (local 70), while Nearly & people di*d. split apart just like REF f0650!
            // Note: rigA has Anchor=[540,960], so child local positions are centered around [540, 960]!
            alpha(b, [6, 0, 9, 99, 66, 100, 69, 0]);
            pan(b, [65, [540, 954],  69, [540, 670]],  0.2, 2.0);
            pan(a, [65, [540, 872],  71, [540, 735]],  0.2, 1.5);
            pan(d, [65, [540, 1040], 71, [540, 1175]], 0.2, 1.5);

            var sl = b.property("ADBE Effect Parade").addProperty("ADBE Slider Control");
            frameK(sl.property(1), [6, 0, 8, 507, 9, 984, 10, 1442, 12, 1778, 14, 2026, 15, 2216, 20, 2552, 25, 2750, 29, 2888, 34, 2963, 38, 2991, 41, 3000]);
            b.property("ADBE Text Properties").property("ADBE Text Document").expression = 'Math.round(effect(1)(1).value)+"+"';
            var fillB = b.property("ADBE Effect Parade").addProperty("ADBE Fill");
            frameK(fillB.property("ADBE Fill-0002"), [0, rgb("#F9FF14"), 14, rgb("#140DFA"), 15, rgb("#F9FF14")], undefined, true);
            addGlow(b, 0.58, 18, 0.40);

            pan(rigA, [5, [540, 1960], 12, [540, 1590], 16, [540, 1465], 24, [540, 1210], 35, [540, 1065], 47, [540, 985], 65, [540, 960], 72, [540, 950]], 1.85, 0.3);
            zoom(rigA, [6, 82, 14, 92, 52, 100, 71, 104], 0.8, 0.6);
            direct(c, 5, 25, 0, [5, 68, 14, 18, 24, 0]);
        });

        // =========================================================================
        // SC07 (652..729): PURE GALWAY KINETIC TYPOGRAPHY!
        // Pure bottom-to-top vertical Position slide (ExpoOut 12/92) out of invisible
        // horizontal baseline matte + halftone shadow + luminous glow + rough ink underline
        // =========================================================================
        var sc07 = comp("SC07  Galway Kinetic Polarity / R7", 77, "#EFEA18");
        safeRun("SC07_GALWAY_R7", function () {
            var c = sc07;
            paper(c, "yellow", 77);
            var black = paper(c, "dark", 77);
            frameK(tr(black, "Opacity"), [0, 0, 30, 100, 57, 0], undefined, true);

            function galwayWord(s, a, b, w, lite, holdFlip) {
                var riseEnd = Math.min(b - 1, a + 6);
                var fadeEnd = Math.min(b - 1, a + 3);
                if (!lite) {
                    // Halftone-dotted offset shadow gliding UP in exact Galway ExpoOut lockstep!
                    var shTxt = txt(c, s + "_ShMatte", s, 548, 972, w, 74, "#000000", a, b, F_SERIF);
                    blur(shTxt, 4.0);
                    setGalwayExpoOut(tr(shTxt, "Position"), F(a), F(riseEnd), [548, 1054], [548, 972]);
                    setKeys(tr(shTxt, "Opacity"), [F(a), F(fadeEnd)], [0, 100], 72, 72);
                    var htSh = fitImage(c, A.tex_halftone_dots_full, 1080, mid, a, b, s + "_HalftoneShadow");
                    htSh.blendingMode = BlendingMode.MULTIPLY;
                    crop(htSh, [[0, 900], [W, 900], [W, 1018], [0, 1018]], 5);
                    alpha(htSh, 64);
                    htSh.setTrackMatte(shTxt, TrackMatteType.ALPHA);
                }
                // Invisible baseline slit matte so text rises crisply out of thin air from editorial baseline!
                var slitMatte = makeRectShape(c, s + "_BaselineMatte", W, 110, 0, WHITE, [540, 954], a, b);
                var tL = txt(c, s, s, 540, 960, w, 74, lite ? "#FFF22F" : "#14120D", a, b, F_SERIF);
                tL.motionBlur = false;
                tL.setTrackMatte(slitMatte, TrackMatteType.ALPHA);

                if (!holdFlip) {
                    // Galway pure vertical bottom-to-top Position ONLY (zero scale bounce, zero horizontal blur!)
                    setGalwayExpoOut(tr(tL, "Position"), F(a), F(riseEnd), [540, 1044], [540, 960]);
                    if (a != 57) setKeys(tr(tL, "Opacity"), [F(a), F(fadeEnd)], [0, 100], 72, 72);
                }

                if (lite) {
                    addGlow(tL, 0.46, 26, 0.72);
                } else {
                    shadow(tL, 10, 14, 140);
                }

                // Clean Galway rough ink accent brush underline on final word "again." + smooth optical dissolve out!
                if (a == 57) {
                    var uPts = [];
                    for (var ui = 0; ui <= 24; ui++) {
                        var ut = ui / 24.0;
                        uPts.push([434 + ut * 212, 1012 + Math.sin(ut * Math.PI) * -4.0 + Math.sin(ut * 12) * 1.4]);
                    }
                    var uObj = makeStrokePath(c, "Galway_Again_Brush", uPts, null, null, false, "#14120D", 7, 60, 77);
                    setGalwayExpoOut(uObj.trimEnd, F(60), F(69), 0, 100);
                    try {
                        var re = uObj.layer.property("ADBE Effect Parade").addProperty("ADBE Roughen Edges");
                        re.property("ADBE Roughen Edges-0003").setValue(2.2);
                        re.property("ADBE Roughen Edges-0006").setValue(24);
                    } catch (e) {}
                    blur(uObj.layer, [71, 0, 76, 26]);
                    blur(tL, [71, 0, 76, 28]);
                    setKeys(tr(tL, "Opacity"), [F(57), F(60), F(71), F(76)], [0, 100, 100, 0], 72, 72);
                    setKeys(tr(uObj.layer, "Opacity"), [F(71), F(76)], [100, 0], 72, 72);
                }
            }
            galwayWord("The",    5, 13, 134, false, false);
            galwayWord("world", 13, 23, 211, false, false);
            galwayWord("never", 23, 30, 195, false, false);
            galwayWord("never", 30, 35, 195, true,  true);
            galwayWord("felt",  35, 45, 111, true,  false);
            galwayWord("safe",  45, 55, 139, true,  false);
            galwayWord("again.", 57, 77, 208, false, false);
        });

        // =========================================================================
        // SC08 (729..835) & SC09 (806..920): Earlier Pre-Frame Entrance + Sleek Marker
        //                                    Tip Locked 1:1 + Exact Timeline Arrival!
        // =========================================================================
        var sc08 = comp("SC08  Archival cutout / R6 marker", 106, "#151416");
        var sc09 = comp("SC09  Decade / R6 timeline", 114, "#151416");
        safeRun("SC08_SC09_R6", function () {
            var c = sc08;
            paper(c, "dark", 106);
            var camera = rig(c, "Rostrum");

            // Earlier entrance (local f3 = global f732 -> clearly sweeping in on f736 just like REF!)
            var a = fitImage(c, A.ArchivalClip, 1134, [540, 925], 3, 106, "Archive / press clipping");
            point(a, [530, 976]);
            bind(a, camera);
            crop(a, [[404, 761], [410, 736], [438, 699], [463, 689], [504, 683], [542, 691], [568, 707], [585, 757], [577, 831], [586, 868], [621, 880], [658, 924], [682, 968], [724, 1084], [727, 1136], [710, 1195], [672, 1230], [601, 1257], [584, 1261], [413, 1255], [426, 1198], [409, 1150], [360, 1125], [341, 1045], [337, 969], [342, 939], [363, 906], [446, 860], [436, 840], [420, 820]], 1);
            addTint(a, "#151419", "#F5F2E8", 99);
            shadow(a, 17, 21, 191);
            pan(a, [3, [-390, 1410], 8, [340, 945], 13, [495, 930], 20, [530, 936], 36, [528, 922]], 1.85, 0.2);
            rot(a, [3, 20, 10, -8, 18, -1, 36, -2]);
            a.motionBlur = true;

            // Natural left hand placing cutout cleanly (NO weird blocky fake sleeve patch!)
            var hand = fitImage(c, A.s08_hand_place, 1180, [220, 1320], 3, 42, "Placement / left hand");
            point(hand, [486, 394]);
            bind(hand, camera);
            rot(hand, [3, -10, 18, -24, 39, -10]);
            shadow(hand, 20, 32, 175);
            pan(hand, [3, [-720, 1610], 9, [95, 1270], 16, [242, 1222], 27, [250, 1204], 31, [268, 1204], 37, [185, 1650], 42, [40, 2320]], 1.65, 1.55);
            hand.motionBlur = true;

            // Tighter double-pass yellow grease-pencil oval
            var v = [], k = [], pen = [], t, i;
            for (i = 0; i <= 104; i++) {
                var ang = 6.05 - 2 * Math.PI * 1.79 * i / 104;
                var xx = 524 + (258 + 15 * Math.sin(ang * 3) + 10 * Math.cos(ang * 2) + i * 0.14) * Math.cos(ang) + 7 * Math.sin(ang * 6) + random() * 4;
                var yy = 948 + (358 + 12 * Math.cos(ang * 3) + 10 * Math.sin(ang * 5) + i * 0.18) * Math.sin(ang) + random() * 5;
                v.push([xx, yy]);
            }
            var times = [[32, 0], [36, 5], [41, 14], [46, 23], [50, 31], [55, 40], [60, 50], [66, 60], [71, 69], [78, 80], [84, 90], [90, 99], [93, 104]];
            for (i = 0; i < times.length; i++) {
                t = times[i];
                k.push(t[0], t[1] * 100 / 104);
                pen.push(t[0], v[t[1]]);
            }
            var mark = stroke(c, "Double pass / grease pencil", v, 19, "#E6E822", 32, 106, k);
            soften(mark, 5);
            bind(mark, camera);

            var banner = makeRectShape(c, "Yellow label", 472, 76, 0, "#F0E91B", [720, 1080], 35, 106);
            bind(banner, camera);
            var tag = txt(c, "Name", "Osama Bin Laden", 720, 1080, 412, 45, N, 35, 106, F_BOLD, -11);
            bind(tag, camera);
            wipe(banner, [35, 100, 45, 0]);
            wipe(tag,    [35, 100, 45, 0]);

            // Sleeker photographic marker hand (880px vs huge 1190px!), anchor DEAD-ON tip [398, 254], NO fake boxy cloth!
            var marker = fitImage(c, A.s08_hand_marker, 880, mid, 22, 102, "Right hand / tip locked to ink");
            point(marker, [398, 254]);
            bind(marker, camera);
            rot(marker, [22, 6, 40, 18, 56, 10, 74, 24, 91, 16]);
            shadow(marker, 10, 24, 105);
            pan(marker, [22, [980, 2080], 27, [820, 1340], 31, [778, 1015]].concat(pen).concat([99, [480, 2140]]), 1.2, 1.5);
            marker.motionBlur = true;

            pan(camera, [0, [540, 960], 60, [537, 960], 82, [530, 948], 89, [485, 978], 95, [290, 992], 100, [-140, 1005], 105, [-880, 1040]], 0.2, 1.95);
            zoom(camera, [0, 92, 20, 95, 52, 108, 88, 122, 105, 116], 0.4, 0.8);
            rot(camera, [0, 0.7, 88, -1, 105, 2]);
            direct(c, 3, 14, 65, [3, 62, 10, 18, 14, 0]);
            direct(c, 90, 106, 90, [90, 0, 97, 52, 104, 145]);

            // SC09 (starts global f0806 = 14f pre-frame overlap with S08, ends f0920!)
            // Local 0 = global 806; global 851 = local 45; global 862 = local 56; global 915 = local 109!
            c = sc09;
            var base9 = paper(c, "dark", 114);
            alpha(base9, [0, 0, 22, 0, 28, 100]);
            var line = rig(c, "Pan / years", [0, 0]);
            bind(stroke(c, "Axis", [[-1400, 0], [5900, 0]], 6, WHITE, 0, 114), line);
            for (var jy = -4; jy <= 16; jy++) {
                var xy = jy * 365, yr = jy + 2001;
                var tick = makeRectShape(c, "Year tick / " + yr, 4, 55, 0, WHITE, [xy, 0], 0, 114);
                bind(tick, line);
                var ly = txt(c, "Year " + yr, "" + yr, xy, -75, 112, 39, (yr == 2001 || yr == 2011) ? Y : WHITE, 0, 114, F_BOLD, 14);
                bind(ly, line);
            }
            // Badge pops at local 57..66 (= global f0863..f0872, matching REF f0861/f0879 1:1!)
            var box9 = makeRectShape(c, "Marker / date", 325, 73, 0, "#F5EB16", [3650, 94], 56, 114);
            bind(box9, line);
            size(box9, [56, [0, 104], 64, [106, 104], 68, [100, 100]], 38);
            var date9 = txt(c, "Date", "2 May 2011", 3650, 94, 218, 44, N, 57, 114, F_BOLD);
            bind(date9, line);
            wipe(date9, [57, 100, 65, 0]);

            // Exact REF timeline timing:
            // f0806..f0820 (local 0..14): pre-frame 2000-2001-2002 gliding cleanly at top!
            // f0822..f0862 (local 16..56): high-speed horizontal whip across 2001 -> 2011 (at f0851=local 45, sits on 2009!)
            // f0863..f0908 (local 57..102): gentle living settle on 2011 + 2 May 2011
            // f0909..f0920 (local 103..114): fast upward whip cleanly off top edge into S10!
            pan(line, [
                0,   [540, 290],
                16,  [535, 395],
                28,  [-280, 505],
                42,  [-2180, 625],
                48,  [-2760, 675],
                56,  [-3110, 726],
                100, [-3110, 730],
                106, [-3110, 560],
                110, [-3110, 140],
                114, [-3110, -480]
            ], 0.4, 1.95);
            zoom(line, [0, 72, 16, 78, 56, 100, 102, 100, 114, 72], 0.6, 1.3);
            rot(line, [0, 0, 28, -0.35, 56, 0, 102, 0, 114, 0.4], 72);
            direct(c, 16, 58, 90, [16, 0, 28, 44, 44, 18, 53, 6, 58, 0]);
            direct(c, 102, 114, 0, [102, 0, 109, 68, 114, 105]);
        });

        // =========================================================================
        // SC10 (915..1049) & SC11 (1030..1064): 4 Distinct Tactical Silhouettes +
        //                                       Seamless Aligned Portal Zoom-Through!
        // =========================================================================
        var sc10 = comp("SC10  Contact print / R6 compound", 134, "#151416");
        var sc11 = comp("SC11  Room / R6 portal zoom", 34, "#151416");
        safeRun("SC10_SC11_R6", function () {
            var c = sc10;
            var bg10 = paper(c, "dark", 134);
            alpha(bg10, [0, 0, 4, 0, 9, 100]);
            var camera = rig(c, "Crane / 35mm to macro");
            var shot = rig(c, "Photo / stabilize");
            bind(shot, camera);

            var frame10 = makeRectShape(c, "Paper border", 527, 390, 0, "#EDEDE5", mid, 0, 134);
            bind(frame10, shot);
            shadow(frame10, 8, 19, 184);

            var img10 = fitImage(c, A.Site, 1080, mid, 0, 134, "Abbottabad / aerial photo");
            point(img10, [552, 888]);
            crop(img10, [[249, 695], [831, 658], [857, 1080], [276, 1118]], 0.2);
            bind(img10, shot);
            tr(img10, "Scale").setValue([84.0, 83.7]);
            rot(img10, 3.6);
            addExposure(img10, 0.04);

            // ALL 4 distinct tactical silhouettes distributed cleanly around the 9-soldier orbit ring!
            var poses = [A.s10_soldier_01, A.s10_soldier_02, A.s10_soldier_03, A.s10_soldier_04];
            var ring = [
                [375, 535], [665, 545], [895, 725], [965, 1025],
                [810, 1295], [545, 1350], [285, 1335], [135, 1145], [155, 785]
            ];
            var orbit = rig(c, "Ring / 9 tactical orbit");
            bind(orbit, camera);
            rot(orbit, [8, -4.5, 62, 5.0], 42);
            for (var jr = 0; jr < ring.length; jr++) {
                var q = ring[jr];
                var poseFtg = poses[jr % poses.length];
                var lS = fitImage(c, poseFtg, 212, q, 0, 134, "Tactical silhouette / " + (jr + 1));
                bind(lS, orbit);
                var uS = tr(lS, "Scale").value[0];
                tr(lS, "Scale").setValue([(jr > 1 && jr < 7 ? -1 : 1) * uS * 0.90, uS]);
                rot(lS, -8 + random() * 16);
                shadow(lS, 5, 9, 145);
                pan(lS, [0, [q[0] * 1.08 - 44, q[1] - 280], 13, [q[0], q[1]], 60, [q[0], q[1]], 78, [540 + (q[0] - 540) * 1.72, 960 + (q[1] - 960) * 1.72]], 1.4, 1.7);
                lS.motionBlur = true;
            }

            var shape = [[417, 969], [662, 877], [580, 1037], [441, 1011], [417, 969]];
            var mark10 = stroke(c, "Compound outline", shape, 2.4, Y, 80, 115, [80, 0, 99, 100]);
            bind(mark10, shot);
            var label10 = txt(c, "Location", "Abbottabad, Pakistan", 512, 1076, 246, 23, WHITE, 80, 116, F_MONO, 0);
            bind(label10, shot);
            wipe(label10, [80, 100, 100, 0]);

            var cut10 = makeRectShape(c, "Map exposure window", 494, 358, 0, "#FFFFFF", mid, 83, 115);
            bind(cut10, shot);
            crop(cut10, [[-123, 9], [122, -83], [40, 77], [-99, 51]]);
            alpha(cut10, [83, 0, 100, 24]);
            cut10.blendingMode = BlendingMode.SCREEN;

            rot(shot, [0, 5.5, 14, -3, 41, -5, 73, -2.5, 93, -0.2, 115, 0, 133, 0.8]);
            zoom(camera, [0, 116, 10, 104, 24, 98, 42, 100, 62, 112, 74, 148, 88, 206, 104, 242, 115, 273, 122, 430, 129, 875, 133, 1070], 1.2, 1.5);
            pan(camera, [0, [554, 1740], 9, [532, 1210], 18, [528, 1060], 34, [536, 920], 62, [534, 890], 84, [537, 888], 102, [506, 902], 115, [498, 898], 124, [434, 819], 132, [396, 797]], 1.7, 1.3);
            direct(c, 0, 13, 0, [0, 82, 6, 30, 13, 0]);
            var flip10 = addAdj(c, "Focus rack", 66, 134);
            blur(flip10, [66, 0, 78, 8, 86, 1, 111, 0.4, 122, 8, 133, 15]);

            // SC11 (global f1030..f1064): Exact screen-space match of S10 compound trapezoid at local 115 (scale 273%, pos [498,898])!
            // At local 115, (x,y) on shot maps to: X = 498 + (x - 540)*2.73, Y = 898 + (y - 960)*2.73:
            // [417,969]->[162,923], [662,877]->[831,671], [580,1037]->[607,1108], [441,1011]->[228,1037] -> ZERO JUMP!
            c = sc11;
            var l11 = fitImage(c, A.Interior, 1250, mid, 0, 34, "Monochrome reconstruction");
            shadow(l11, 3, 5);
            zoom(l11, [0, 129, 9, 141, 22, 151, 33, 166], 0.8, 0.9);
            pan(l11, [0, [563, 933], 12, [589, 869], 24, [597, 826], 33, [617, 801]], 0.6, 0.8);
            rot(l11, [0, 2.0, 12, 0.6, 33, -0.65]);
            addExposure(l11, -0.44);

            var m11 = makeNull(c, "Iris / expanding print", false, 0, 34);
            point(m11, [498, 898]);
            tr(m11, "Position").setValue([498, 898]);
            var poly = [[162, 923], [831, 671], [607, 1108], [228, 1037]];
            var matte11 = primitive(c, "Portal matte", WHITE, 0, 34);
            crop(matte11, poly, 2);
            bind(matte11, m11);
            l11.setTrackMatte(matte11, TrackMatteType.ALPHA);

            var line11 = stroke(c, "Portal edge", poly.concat([poly[0]]), 6, "#EAE818", 0, 22);
            bind(line11, m11);
            blur(line11, [0, 1, 7, 3, 16, 8]);
            zoom(m11, [0, 100, 5, 148, 10, 245, 15, 440, 19, 820, 24, 1080, 33, 1180], 1.2, 0.4);
            var adj11 = addAdj(c, "Lens", 0, 34);
            blur(adj11, [0, 7, 5, 1.2, 22, 1.4, 29, 2.2, 33, 12]);
        });

        // =========================================================================
        // SC12a (1064..1238) & SC12b (1238..1292): Dark Fade-In + Green Drop Box +
        //                                          Left-Anchored Monochrome CTA!
        // =========================================================================
        var pcS12UI = addComp("PC_S12_EarnEdits_UI_Live", 228, "#161618", fPrecomps);
        safeRun("PC_S12_UI_R6", function () {
            var uiRig = makeNull(pcS12UI, "S12_UI_Drift", false, 0, 228);
            tr(uiRig, "Anchor Point").setValue([W / 2, H / 2]);
            tr(uiRig, "Position").setValue([W / 2, H / 2]);
            tr(uiRig, "Scale").setValue([100, 100]);

            // Start moody dark at f1064..f1068 (faint top toolbar matching REF f1065!), rising smoothly over f1068..f1098!
            var ui = fitImage(pcS12UI, A.s12_ae_ui_panel, 1080, [W / 2, H / 2], 0, 228, "S12_UI_Panel_2x");
            alpha(ui, [0, 14, 6, 18, 18, 56, 34, 100]);
            parentAt(ui, uiRig, [W / 2, H / 2]);

            // Live updated R6 scenes playing inside the AE viewport!
            var pv  = placePrecomp(pcS12UI, sc01a, 99, 214, "Scene monitor");
            size(pv, 41.0); bind(pv, uiRig); tr(pv, "Position").setValue([250, 639]);
            var pv2 = placePrecomp(pcS12UI, sc02, 214, 228, "Next scene");
            size(pv2, 41.0); bind(pv2, uiRig); tr(pv2, "Position").setValue([250, 639]);

            function thumbnail(compT, f, w, h, x, y, enterF) {
                var t = placePrecomp(pcS12UI, compT, 0, 228, "Library / " + compT.name);
                t.timeRemapEnabled = true;
                t.property("ADBE Time Remapping").expression = "" + (f / 30);
                t.outPoint = F(228);
                tr(t, "Position").setValue([x, y]);
                tr(t, "Scale").setValue([w * 100 / 1080, h * 100 / 1920]);
                bind(t, uiRig);
                alpha(t, [0, 0, enterF, 0, enterF + 14, 100]);
                return t;
            }
            thumbnail(sc01a, 55, 159, 219, 595, 595, 22);
            thumbnail(sc04,  43, 159, 216, 595, 909, 26);
            thumbnail(sc05,  72, 156, 216, 778, 595, 24);
            thumbnail(sc10,  50, 156, 216, 967, 909, 28);

            // Green selection outline on card #1 (f1136..f1156 = local 72..92) + green timeline drop zone (local 82..98)!
            var selBox = stroke(pcS12UI, "Card_Green_Select", [[514, 484], [676, 484], [676, 706], [514, 706], [514, 484]], 4, "#6BE06B", 72, 94);
            bind(selBox, uiRig);
            var dropZone = makeRectShape(pcS12UI, "Timeline_Green_DropZone", 330, 54, 6, "#5CE06B", [560, 1345], 82, 99);
            alpha(dropZone, [82, 0, 86, 28, 96, 36, 99, 0]);
            bind(dropZone, uiRig);

            var ghost = placePrecomp(pcS12UI, sc01a, 78, 101, "Drag / scene 01");
            ghost.timeRemapEnabled = true;
            ghost.property("ADBE Time Remapping").expression = "1.67";
            ghost.outPoint = F(101);
            size(ghost, 8.5);
            alpha(ghost, 84);
            bind(ghost, uiRig);
            pan(ghost, [78, [611, 536], 90, [462, 1280], 100, [454, 1348]], 0.5, 0.8);
            ghost.motionBlur = true;

            // Animated blue timecode overlay
            var tcBg = makeRectShape(pcS12UI, "S12_TC_Mask", 94, 22, 4, "#21344D", [162, 1102], 98, 228);
            parentAt(tcBg, uiRig, [162, 1102]);
            var tcTxt = addTextLayer(pcS12UI, "S12_TC_Live", "0:00:00:00", F_MONO, 13, "#6EB5FF", 0, C, [162, 1102], 98, 228);
            tcTxt.property("ADBE Text Properties").property("ADBE Text Document").expression =
                'var f = Math.max(0, Math.round((time - 98/30)*30)); var ss = Math.floor(f/30); var ff = f%30; "0:00:0" + ss + ":" + (ff<10?"0":"") + ff;';
            parentAt(tcTxt, uiRig, [162, 1102]);

            var barSpecs = [
                { name: "Cloud Sky Overlay",  hex: "#B9B2E8", x: 560, w: 310, enter: 98 },
                { name: "THE DEADLIEST",      hex: "#E66B6B", x: 540, w: 230, enter: 100 },
                { name: "TERRORIST ATTACK",   hex: "#E66B6B", x: 560, w: 195, enter: 102 },
                { name: "Plane + Impact FX",  hex: "#6B8BE6", x: 550, w: 185, enter: 103 },
                { name: "Twin Towers Cutout", hex: "#6B8BE6", x: 535, w: 265, enter: 105 },
                { name: "City Skyline BG",    hex: "#6BC6A8", x: 560, w: 310, enter: 106 }
            ];
            for (var b = 0; b < barSpecs.length; b++) {
                var bs = barSpecs[b], by = 1320 + b * 46;
                var bLbl = addTextLayer(pcS12UI, "TL_Lbl_" + b, bs.name, F_UI, 18, "#D4D4D4", 0, ParagraphJustification.LEFT_JUSTIFY, [195, by], bs.enter, 228);
                parentAt(bLbl, uiRig, [195, by]);
                var bar = makeRectShape(pcS12UI, "TL_Bar_" + b, bs.w, 26, 3, bs.hex, [bs.x, by], bs.enter, 228);
                var vFill = bar.property("ADBE Root Vectors Group").property(1).property("ADBE Vectors Group").property("ADBE Vector Graphic - Fill").property("ADBE Vector Fill Color");
                setKeys(vFill, [F(bs.enter), F(bs.enter + 3), F(bs.enter + 6)], [rgb("#FFFFFF"), rgb("#FFFFFF"), rgb(bs.hex)], undefined, undefined, true);
                parentAt(bar, uiRig, [bs.x, by]);
            }
            for (var b2 = 0; b2 < 6; b2++) {
                var by2 = 1600 + b2 * 44;
                var bar2 = makeRectShape(pcS12UI, "TL_Bar2_" + b2, 260, 24, 3, "#E8E8E8", [790, by2], 154 + b2 * 2, 228);
                parentAt(bar2, uiRig, [790, by2]);
            }
            for (var u = 0; u < 12; u++) {
                var uy = u < 6 ? 1320 + 46 * u : 1600 + 44 * (u - 6);
                var ua = u < 6 ? 98 + u : 154 + (u - 6) * 2;
                var strip = makeRectShape(pcS12UI, "Timeline lane " + u, 1080, 1, 0, "#494949", [540, uy + 18], ua, 228);
                bind(strip, uiRig);
                var ctrls = addTextLayer(pcS12UI, "Layer control " + u, "o  .  /   " + (u + 1), F_MONO, 12, "#aaaab0", 6, C, [44, uy], ua, 228);
                bind(ctrls, uiRig);
                if (u > 5) bind(addTextLayer(pcS12UI, "Footage " + u, ["Paper Transition", "Highlighter", "Date", "Archive", "Map inset", "Route"][u - 6], F_UI, 16, "#d6d4ca", 0, C, [193, uy], ua, 228), uiRig);
            }
            var ruler = addTextLayer(pcS12UI, "Timeline ruler", "00f      10f      20f      01:00f      10f      20f      02:00f      10f", F_MONO, 15, "#C8C8CB", 8, C, [719, 1271], 0, 228);
            bind(ruler, uiRig);
            alpha(ruler, [0, 0, 12, 0, 34, 100]);

            var cti = makeRectShape(pcS12UI, "S12_Playhead_CTI", 3, 560, 0, "#2A8BF1", [420, 1560], 0, 228);
            parentAt(cti, uiRig, [420, 1560]);
            alpha(cti, [0, 0, 12, 0, 34, 100]);
            setKeys(tr(cti, "Position"), [F(98), F(227)], [[420, 1560], [660, 1560]], 0.1, 0.1);

            var cur = fitImage(pcS12UI, A.s12_cursor, 42, [600, 620], 45, 228, "S12_Cursor");
            parentAt(cur, uiRig, [760, 820]);
            pan(cur, [45, [760, 820], 78, [585, 520], 94, [510, 1340], 134, [585, 520], 154, [620, 1620]], 0.3, 0.3);
            cur.motionBlur = true;

            var badge = fitImage(pcS12UI, A.s12_drag_badge, 36, [535, 1365], 98, 103, "S12_Green_Drag_Badge");
            parentAt(badge, uiRig, [565, 1280]);
            setKeys(tr(badge, "Position"), [F(98), F(102)], [[565, 1280], [535, 1365]], 0.1, 0.1);
            badge.motionBlur = true;

            zoom(uiRig, [0, 100, 173, 102.5], 0.5, 0.5);
        });

        var sc12a = comp("SC12a_EarnEdits_UI_Demo", 174, "#161618");
        safeRun("SC12a_R6", function () {
            placePrecomp(sc12a, pcS12UI, 0, 174, "S12a_UI_Live");
            var pill = makeRectShape(sc12a, "S12a_Ocean_Pill_BG", 176, 66, 10, "#121212", [W / 2, 1396], 0, 1);
            alpha(pill, 86);
            addTextLayer(sc12a, "S12a_Ocean_Pill_Txt", "ocean.", F_UI, 42, "#FFFFFF", 0, C, [W / 2, 1396], 0, 1);
        });

        var sc12b = comp("SC12b_Monochrome_Blur_CTA", 54, "#161618");
        safeRun("SC12b_R6", function () {
            var bgLyr = placePrecomp(sc12b, pcS12UI, -174, 54, "S12b_UI_Zoom_Precomp");
            bgLyr.startTime = F(-174);
            bgLyr.inPoint = F(0);
            bgLyr.outPoint = F(54);
            // Left-biased anchor over the dark preview monitor so CTA sits over moody dark sky (matching REF f1268!)
            point(bgLyr, [320, 740]);
            tr(bgLyr, "Position").setValue([320, 740]);
            pan(bgLyr, [0, [320, 740], 28, [470, 880], 53, [495, 900]], 0.5, 0.2);
            zoom(bgLyr, [0, 100, 28, 126, 53, 132], 0.5, 0.2);

            var tintFx = addTint(bgLyr, "#000000", "#FFFFFF", 0);
            setKeys(tintFx.property("ADBE Tint-0003"), [F(0), F(12)], [0, 100], 30, 82);
            var expBg = addExposure(bgLyr, 0);
            setKeys(expBg.property("ADBE Exposure2-0003"), [F(0), F(14)], [0, -0.88], 30, 84);
            var gBlur = addGaussBlur(bgLyr, 0);
            setKeys(gBlur.property("ADBE Gaussian Blur 2-0001"), [F(0), F(24)], [0, 24], 30, 84);

            var dim = sc12b.layers.addSolid([0, 0, 0], "S12b_Dim", W, H, 1.0, sc12b.duration);
            alpha(dim, [0, 0, 16, 26]);

            var ctaBar = makeRectShape(sc12b, "S12b_CTA_Bar", 464, 86, 0, "#EAEAEA", [W / 2, 888], 6, 54);
            addDropShadow(ctaBar, 200, 135, 16, 26);
            wipe(ctaBar, [6, 100, 15, 0], 270, 14);
            var ls = ctaBar.property("ADBE Effect Parade").addProperty("CC Light Sweep");
            try {
                ls.property("CC Light Sweep-0005").setValue(18);
                ls.property("CC Light Sweep-0006").setValue(14);
                ls.property("CC Light Sweep-0003").setValue(78);
                setKeys(ls.property("CC Light Sweep-0001"), [F(14), F(46)], [[220, 888], [860, 888]], 0.1, 0.1);
            } catch (e) {}

            var ctaTxt = addTextLayer(sc12b, "S12b_CTA_Text", "Comment \u201CEarn\u201D", "ArialMT", 56, "#000000", -18, C, [W / 2, 888], 8, 54);
            wipe(ctaTxt, [8, 100, 17, 0], 270, 12);

            // Earlier, tighter word-by-word baseline snap matching REF f1268 & f1288 (centered anchors spaced cleanly!)
            var w1 = addTextLayer(sc12b, "S12b_GET",  "GET",   F_UI, 42, "#FFFFFF", 16, C, [418, 984], 25, 54);
            var w2 = addTextLayer(sc12b, "S12b_THE",  "THE",   F_UI, 42, "#FFFFFF", 16, C, [524, 984], 28, 54);
            var w3 = addTextLayer(sc12b, "S12b_LINK", "LINK.", F_UI, 42, "#FFFFFF", 16, C, [644, 984], 31, 54);
            addDropShadow(w1, 195, 135, 4, 12);
            addDropShadow(w2, 195, 135, 4, 12);
            addDropShadow(w3, 195, 135, 4, 12);
            pan(w1, [25, [418, 1002], 32, [418, 984]], 0.4, 0.1);
            pan(w2, [28, [524, 1006], 35, [524, 984]], 0.4, 0.1);
            pan(w3, [31, [644, 1010], 38, [644, 984]], 0.4, 0.1);
            alpha(w1, [25, 0, 29, 100]);
            alpha(w2, [28, 0, 32, 100]);
            alpha(w3, [31, 0, 35, 100]);
        });

        // =========================================================================
        // Global Monospace Caption Pills (Consolas, exact Whisper/REF word timings!)
        // =========================================================================
        var pcCaps = addComp("PC_Global_Caption_Pills", TOTAL_F, "#000000", fPrecomps);
        safeRun("SUBTITLES_R6", function () {
            var cues = [
                [150, "September"], [169, "11th,"], [189, "2001."], [222, ""],
                [230, "19"], [252, "Al-Qaeda"], [269, "hijackers"], [289, "seized"], [303, "four"], [314, "planes."],
                [338, "Two"], [354, "crashed"], [368, "into"], [373, "the"], [378, "twin"], [385, "towers."],
                [408, "One"], [423, "hit"], [429, "the"], [435, "Pentagon."],
                [458, "The"], [467, "fourth"], [479, "went"], [483, "down"], [489, "in"], [493, "Pennsylvania"],
                [518, "after"], [528, "passengers"], [548, "fought"], [554, "back."],
                [574, "Nearly"], [589, "3,000"], [617, "people"], [629, "died."], [649, "The"], [652, ""],
                [729, "Al-Qaeda's"], [747, "leader"], [764, "Osama"], [774, "bin"], [784, "Laden"], [794, "vanished."],
                [824, "10"], [832, "years"], [840, "later,"], [853, "on"], [859, "May"], [868, "2nd,"], [883, "2011"], [900, "US"],
                [929, "Navy"], [940, "SEALs"], [949, "raided"], [963, "his"], [969, "hideout"], [983, "in"], [988, "Abbottabad,"], [1004, "Pakistan"],
                [1029, "and"], [1035, "killed"], [1044, "him."], [1061, ""]
            ];
            for (var i = 0; i < cues.length - 1; i++) {
                var txt0 = cues[i][1];
                if (!txt0) continue;
                var a = cues[i][0], b = cues[i + 1][0];
                var lB = makeRectShape(pcCaps, "Back " + a, txt0.length * 30 + 53, 94, 0, "#1E1E1E", [540, 1298], a, b);
                alpha(lB, 68);
                addTextLayer(pcCaps, "Word / " + a, txt0, F_MONO, 52, WHITE, 0, C, [540, 1297], a, b);
            }
            var beats = [150, 242, 320, 580, 729, 841, 920, 995];
            for (var x = 0; x < beats.length; x++) {
                var v = beats[x], lA = addAdj(pcCaps, "Rack / " + v, v - 1, v + 4);
                blur(lA, [v - 1, 3, v, 17, v + 3, 0]);
            }
        });

        // =========================================================================
        // MAIN COMP: Assemble Scenes + RESTORED SPLIT-FPS POSTERIZE CADENCE + HALFTONE
        // =========================================================================
        var main = addComp("Main", TOTAL_F, "#1B1B1B", fComps);
        safeRun("MAIN_R6", function () {
            placePrecomp(main, sc01a,  0,  115, "S01_Opening");
            placePrecomp(main, sc02,  115,  150, "S02_Clouds");
            placePrecomp(main, sc03,  150,  240, "S03_Sept");
            placePrecomp(main, sc04,  240,  320, "S04_19Cards");
            placePrecomp(main, sc05,  320,  580, "S05_Map");
            placePrecomp(main, sc06,  580,  652, "S06_Counter");
            placePrecomp(main, sc07,  652,  729, "S07_Polarity");
            placePrecomp(main, sc08,  729,  835, "S08_HandCutout");
            placePrecomp(main, sc09,  806,  920, "S09_Timeline");
            placePrecomp(main, sc10,  915, 1049, "S10_Ring9");
            placePrecomp(main, sc11, 1030, 1064, "S11_Portal");
            placePrecomp(main, sc12a, 1064, 1238, "S12a_UI");
            placePrecomp(main, sc12b, 1238, 1292, "S12b_CTA");

            // UNIFIED ~15FPS ARTISANAL EDITORIAL CADENCE (+ 10fps tactile stop-motion on S04 19-card collage!)
            addPosterize(main, "Cadence_15fps_S01_S03",    15,    0,  240);
            addPosterize(main, "Cadence_10fps_S04_Collage", 10, 240,  312);
            addPosterize(main, "Cadence_15fps_S04Exit_S12", 15, 312, 1292);

            // Global Halftone Dot Screen (stronger on S01/S02 sky matching REF!)
            var ht = fitImage(main, A.tex_halftone_oval, 1080, [W / 2, H / 2], 0, 1064, "Global_Halftone_Overlay");
            ht.blendingMode = BlendingMode.MULTIPLY;
            setKeys(
                tr(ht, "Opacity"),
                [F(0), F(115), F(150), F(320), F(590), F(595), F(652), F(682), F(709), F(729)],
                [66,   54,     28,     38,     28,     36,     32,     38,     32,     38],
                undefined, undefined, true
            );

            // PERIPHERAL RADIAL LENS BLUR VIGNETTE (Center 100% tack-sharp, surrounding perimeter melts into soft optical blur!)
            var pBlurAdj = addAdj(main, "Global_Peripheral_Lens_Blur", 0, 1064);
            var pGb = addGaussBlur(pBlurAdj, 22);
            setKeys(
                pGb.property("ADBE Gaussian Blur 2-0001"),
                [F(0), F(240), F(320), F(1064)],
                [24,   15,     22,     22],
                undefined, undefined, true
            );
            addOvalMask(pBlurAdj, W / 2, H / 2, 345, 550, true, [245, 290]);

            // SOFT OPTICAL VIGNETTE FALLOFF (frames sharp center cleanly without darkening center content!)
            var pVigAdj = addAdj(main, "Global_Optical_Vignette", 0, 1064);
            var pExp = addExposure(pVigAdj, -0.52);
            setKeys(
                pExp.property("ADBE Exposure2-0003"),
                [F(0), F(150), F(320), F(652), F(682), F(709), F(729)],
                [-0.55, -0.28, -0.55,  -0.30,  -0.55,  -0.30,  -0.55],
                undefined, undefined, true
            );
            addOvalMask(pVigAdj, W / 2, H / 2, 370, 600, true, [285, 340]);

            // Global caption pills (ABOVE peripheral vignette blur so captions remain 100% razor sharp!)
            placePrecomp(main, pcCaps, 0, 1064, "Global_Caption_Pills");

            // Broadcast-limited 48kHz audio bed
            var aud = main.layers.add(A.audio);
            aud.name = "Parity_Audio_48k";
            aud.inPoint = 0;
            aud.outPoint = DUR;
        });

        log("Graph / smooth Bezier keys=" + graphKeys + " nonzero_endpoint=" + graphMoving + " linear_keys=" + graphLinear);
        log("Comp count and total items: " + app.project.numItems);
        var outFile = new File(OUT_AEP);
        app.project.save(outFile);
        log("Saved R7 AEP: " + outFile.fsName);
        log("DONE totalErrors=" + totalErrors);
    } catch (fatal) {
        totalErrors++;
        log("FATAL: " + fatal.toString() + " (line " + fatal.line + ")");
        log("DONE totalErrors=" + totalErrors);
    } finally {
        try { app.endSuppressDialogs(false); } catch (e2) {}
        flushLog();
        try { app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES); } catch (e3) {}
        app.quit();
    }
})();
