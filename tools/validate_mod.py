#!/usr/bin/env python3
"""
GangsOfSinCity Warband / Linux Stability Validator.
Verifies:
  1. module.ini line endings (zero bare CR), no duplicate load_resource vs load_mod_resource,
     and every load_mod_resource exists in Resource/ (case-sensitive).
  2. troops.txt header structure & valid upgrade/faction/item indices.
  3. scripts.txt / simple_triggers.txt / triggers.txt / conversation.txt try_begin..try_end
     block balance.
  4. Case-sensitive texture references in Resource/texture.brf vs Textures/.
  5. All Textures/*.dds are valid DDS with power-of-two dimensions.
  6. Case-sensitive audio references in sounds.txt vs Sounds/, and zero unused audio in
     Sounds/ or Music/.
  7. Every mtf_module_track entry in music.txt exists in Music/ (case-sensitive).
  8. Every active (non-pf_disabled) party in parties.txt falls inside module.ini camera bounds.
  9. Zero unused BRFs in Resource/ and zero orphan .sco files in SceneObj/.
"""
import os
import re
import sys
import struct

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERRORS = []


def err(msg):
    ERRORS.append(msg)
    print(f"[FAIL] {msg}")


def ok(msg):
    print(f"[PASS] {msg}")


def check_module_ini():
    p = os.path.join(ROOT, "module.ini")
    raw = open(p, "rb").read()
    cr_only = len(re.findall(rb"\r(?!\n)", raw))
    if cr_only:
        err(f"module.ini contains {cr_only} bare CR (\\r) line endings")

    mod_res, common_res = [], []
    bounds = {}
    for line in raw.decode("latin1").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("load_mod_resource") and "=" in s:
            mod_res.append(s.split("=", 1)[1].strip())
        elif s.startswith("load_resource") and "=" in s:
            common_res.append(s.split("=", 1)[1].strip())
        elif "=" in s:
            k, v = [x.strip() for x in s.split("=", 1)]
            if k in ("map_min_x", "map_max_x", "map_min_y", "map_max_y"):
                bounds[k] = float(v)

    res_files = set(os.listdir(os.path.join(ROOT, "Resource")))
    missing = [r for r in mod_res if f"{r}.brf" not in res_files]
    if missing:
        err(f"load_mod_resource missing in Resource/: {missing}")

    dups = sorted(set(mod_res) & set(common_res))
    if dups:
        err(f"Duplicate load_mod_resource and load_resource entries: {dups}")

    if not cr_only and not missing and not dups:
        ok(f"module.ini clean LF, {len(mod_res)} load_mod_resource verified in Resource/, 0 duplicates")

    unused_brfs = sorted(
        f for f in res_files
        if f.lower().endswith(".brf") and f[:-4] not in set(mod_res)
    )
    if unused_brfs:
        err(f"Unused BRFs in Resource/: {unused_brfs}")
    else:
        ok(f"Resource/: 0 unused BRF files ({len(mod_res)}/18 loaded)")

    return bounds


def check_party_bounds(bounds):
    PF_DISABLED = 0x100
    min_x, max_x = bounds["map_min_x"], bounds["map_max_x"]
    min_y, max_y = bounds["map_min_y"], bounds["map_max_y"]
    lines = [
        l.strip()
        for l in open(os.path.join(ROOT, "parties.txt"), "r", encoding="latin1")
        if l.strip()
    ]
    active_cnt = 0
    oob = []
    for line in lines[2:]:
        parts = line.split()
        if len(parts) >= 17 and parts[0] == "1":
            flags = int(parts[5])
            if flags & PF_DISABLED:
                continue
            active_cnt += 1
            x, y = float(parts[14]), float(parts[15])
            if not (min_x <= x <= max_x and min_y <= y <= max_y):
                oob.append((parts[3], x, y))
    if oob:
        err(f"Active parties outside module.ini camera bounds: {oob}")
    else:
        ok(f"parties.txt: all {active_cnt} active parties within camera bounds X=[{min_x:.1f}, {max_x:.1f}] Y=[{min_y:.1f}, {max_y:.1f}]")


def check_scenes():
    scn_text = open(os.path.join(ROOT, "scenes.txt"), "r", encoding="latin1").read()
    scn_ids = set(re.findall(r"^scn_(\S+)", scn_text, re.M))
    sco_dir = os.path.join(ROOT, "SceneObj")
    sco_files = sorted(f for f in os.listdir(sco_dir) if f.lower().endswith(".sco"))
    orphans = []
    for fn in sco_files:
        base = fn[:-4]
        sid = base[4:] if base.startswith("scn_") else base
        if sid not in scn_ids:
            orphans.append(fn)
    if orphans:
        err(f"Orphan .sco files in SceneObj/ not in scenes.txt: {orphans}")
    else:
        ok(f"SceneObj/: all {len(sco_files)} .sco files match scenes.txt (0 orphans)")


def check_troops():
    trp_lines = open(os.path.join(ROOT, "troops.txt"), "r", encoding="latin1").read().splitlines()
    n_trps = int(trp_lines[1].strip())
    n_facs = int(open(os.path.join(ROOT, "factions.txt"), "r", encoding="latin1").read().splitlines()[1].strip())
    n_items = int(open(os.path.join(ROOT, "item_kinds1.txt"), "r", encoding="latin1").read().splitlines()[1].strip())

    is_v2 = trp_lines[0].strip().endswith("2")
    expected_len = 10 if is_v2 else 9
    # Collect firearm item indices (itp_type_pistol=16, itp_type_musket=17)
    itm_lines = open(os.path.join(ROOT, "item_kinds1.txt"), "r", encoding="latin1").read().splitlines()
    firearm_ids = set()
    idx_i = 0
    for l in itm_lines[2:]:
        s = l.strip()
        if s.startswith("itm_"):
            p = s.split()
            n_m = int(p[3])
            flags = int(p[4 + n_m * 2])
            if (flags & 0xFF) in (16, 17):
                firearm_ids.add(idx_i)
            idx_i += 1

    i, count = 2, 0
    bad = 0
    low_fwp = []
    while i < len(trp_lines) and count < n_trps:
        line = trp_lines[i].strip()
        if not line:
            i += 1
            continue
        parts = line.split()
        if len(parts) != expected_len or not parts[0].startswith("trp_"):
            err(f"troops.txt line {i+1}: malformed header {parts[:3]} (len={len(parts)})")
            bad += 1
        else:
            tid = parts[0]
            off = 1 if is_v2 else 0
            fac, up1, up2 = int(parts[6 + off]), int(parts[7 + off]), int(parts[8 + off])
            if not (0 <= fac < n_facs):
                err(f"troops.txt {tid}: invalid faction {fac}")
                bad += 1
            if not (0 <= up1 < n_trps) or not (0 <= up2 < n_trps):
                err(f"troops.txt {tid}: invalid upgrades ({up1}, {up2})")
                bad += 1
            inv = trp_lines[i + 1].strip().split()
            has_gun = False
            for k in range(0, len(inv), 2):
                iid = int(inv[k])
                if iid >= n_items:
                    err(f"troops.txt {tid}: OOB item {iid}")
                    bad += 1
                if iid in firearm_ids:
                    has_gun = True
            wps = [int(x) for x in trp_lines[i + 3].strip().split()]
            if has_gun and (len(wps) < 7 or wps[6] < 20):
                low_fwp.append((tid, wps[6] if len(wps) >= 7 else -1))
        count += 1
        i += 6

    if low_fwp:
        err(f"troops.txt firearm-equipped troops with firearm WP < 20: {low_fwp}")
    if bad == 0 and not low_fwp and count == n_trps:
        ok(f"troops.txt (v{'2' if is_v2 else '1'}): {count}/{n_trps} troops verified (upgrades, factions, items, firearm WP)")


def check_script_blocks():
    BLOCK_OPEN = {4, 6, 7, 11, 12, 16, 17}
    unbal = []

    def scan(toks, pos, label):
        n_ops = int(toks[pos])
        pos += 1
        depth = 0
        for _ in range(n_ops):
            raw_op = int(toks[pos])
            na = int(toks[pos + 1])
            pos += 2 + na
            op = raw_op & 0x0FFFFFFF
            if op in BLOCK_OPEN:
                depth += 1
            elif op == 3:
                depth -= 1
                if depth < 0:
                    unbal.append((label, "extra_try_end"))
                    depth = 0
            elif op == 5 and depth == 0:
                unbal.append((label, "else_at_0"))
        if depth != 0:
            unbal.append((label, f"unclosed_{depth}"))
        return pos

    scr = open(os.path.join(ROOT, "scripts.txt"), "r", encoding="latin1").read().splitlines()
    for idx in range(2, len(scr), 2):
        scan(scr[idx + 1].strip().split(), 0, f"script:{scr[idx].split()[0]}")

    st = open(os.path.join(ROOT, "simple_triggers.txt"), "r", encoding="latin1").read().splitlines()
    for idx, l in enumerate(st[2:]):
        t = l.strip().split()
        if len(t) >= 2:
            scan(t, 1, f"simple_trigger:{idx}")

    tr = open(os.path.join(ROOT, "triggers.txt"), "r", encoding="latin1").read().splitlines()
    for idx, l in enumerate(tr[2:]):
        t = l.strip().split()
        if len(t) >= 5:
            p = scan(t, 3, f"trigger:{idx}:cond")
            scan(t, p, f"trigger:{idx}:cons")

    conv = open(os.path.join(ROOT, "conversation.txt"), "r", encoding="latin1").read().splitlines()
    for l in conv[2:]:
        t = l.strip().split()
        if len(t) >= 6:
            p = scan(t, 3, f"dialog:{t[0]}:cond")
            if p + 2 < len(t):
                scan(t, p + 2, f"dialog:{t[0]}:cons")

    if unbal:
        err(f"Unbalanced try_begin/try_end blocks: {unbal}")
    else:
        ok("All script/trigger/dialog blocks balanced (0 unclosed try blocks)")


def check_case_dds_and_audio():
    tex_dir = os.path.join(ROOT, "Textures")
    tex_files = set(os.listdir(tex_dir))
    tex_lower = {f.lower(): f for f in tex_files}

    # texture.brf case check
    data = open(os.path.join(ROOT, "Resource", "texture.brf"), "rb").read()
    pos = 0
    def u32():
        nonlocal pos
        v = struct.unpack_from("<I", data, pos)[0]
        pos += 4
        return v
    def rstr():
        nonlocal pos
        l = u32()
        s = data[pos:pos + l].decode("latin1")
        pos += l
        return s

    tag = rstr()
    assert tag == "texture"
    cnt = u32()
    tex_case_errs = []
    for _ in range(cnt):
        t = rstr()
        u32()
        td = t if t.lower().endswith(".dds") else t + ".dds"
        if td not in tex_files and td.lower() in tex_lower:
            tex_case_errs.append((t, tex_lower[td.lower()]))
    if tex_case_errs:
        err(f"texture.brf case mismatches: {tex_case_errs}")
    else:
        ok(f"Resource/texture.brf: all {cnt} texture refs match Textures/ case-sensitively")

    # DDS PoT check
    bad_dds = []
    dds_cnt = 0
    for f in sorted(tex_files):
        if not f.lower().endswith(".dds"):
            continue
        dds_cnt += 1
        hdr = open(os.path.join(tex_dir, f), "rb").read(128)
        if len(hdr) < 128 or hdr[:4] != b"DDS ":
            bad_dds.append((f, "invalid header"))
            continue
        h, w = struct.unpack_from("<II", hdr, 12)
        if not (w > 0 and (w & (w - 1)) == 0 and h > 0 and (h & (h - 1)) == 0):
            bad_dds.append((f, f"non-PoT {w}x{h}"))
    if bad_dds:
        err(f"Invalid or non-PoT DDS files: {bad_dds}")
    else:
        ok(f"Textures/: all {dds_cnt} DDS files valid and power-of-two")

    # sounds.txt case & unused check
    snd_files = {f for f in os.listdir(os.path.join(ROOT, "Sounds")) if f.lower().endswith((".ogg", ".wav", ".mp3"))}
    snd_lower = {f.lower(): f for f in snd_files}
    s_lines = open(os.path.join(ROOT, "sounds.txt"), "r", encoding="latin1").read().splitlines()
    n_sf = int(s_lines[1].strip())
    used_sounds = set()
    snd_case_errs = []
    for line in s_lines[2:2 + n_sf]:
        fn = line.strip().split()[0]
        used_sounds.add(fn)
        if fn not in snd_files and fn.lower() in snd_lower:
            snd_case_errs.append((fn, snd_lower[fn.lower()]))
    unused_sounds = sorted(snd_files - used_sounds)
    if snd_case_errs:
        err(f"sounds.txt case mismatches: {snd_case_errs}")
    if unused_sounds:
        err(f"Unused audio in Sounds/: {unused_sounds}")
    if not snd_case_errs and not unused_sounds:
        ok(f"sounds.txt: 0 case mismatches, 0 unused files in Sounds/ ({len(snd_files)} used)")

    # music.txt mtf_module_track & unused check
    MTF_MODULE_TRACK = 0x10000000
    mus_files = {f for f in os.listdir(os.path.join(ROOT, "Music")) if f.lower().endswith((".ogg", ".wav", ".mp3"))}
    m_lines = [l.strip() for l in open(os.path.join(ROOT, "music.txt"), "r", encoding="latin1") if l.strip()]
    used_music = set()
    missing_mod_tracks = []
    for line in m_lines[1:]:
        parts = line.split()
        fn = parts[0]
        flags = int(parts[1])
        used_music.add(fn)
        if (flags & MTF_MODULE_TRACK) and fn not in mus_files:
            missing_mod_tracks.append(fn)
    unused_music = sorted(mus_files - used_music)
    if missing_mod_tracks:
        err(f"music.txt mtf_module_track missing in Music/: {missing_mod_tracks}")
    if unused_music:
        err(f"Unused audio in Music/: {unused_music}")
    if not missing_mod_tracks and not unused_music:
        ok(f"music.txt: all mtf_module_track files exist in Music/, 0 unused files ({len(mus_files)} tracks)")


if __name__ == "__main__":
    bounds = check_module_ini()
    check_party_bounds(bounds)
    check_scenes()
    check_troops()
    check_script_blocks()
    check_case_dds_and_audio()
    if ERRORS:
        print(f"\nValidation FAILED with {len(ERRORS)} error(s).")
        sys.exit(1)
    print("\nAll validation checks PASSED.")
