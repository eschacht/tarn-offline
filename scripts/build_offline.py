#!/usr/bin/env python3
"""
Reproducible bundler for Tarn-Offline.html.

1. Prunes PP-OCRv6 Small `rec.onnx` + `chars.json` from 18,710 CJK/multilingual
   classes to 1,755 European/Latin characters & symbols and drops the terminal
   Softmax node.
2. Rounds large multi-dimensional float32 weight tensors in `det.onnx` and
   `rec.onnx` to float16 mantissa precision for high Gzip compressibility.
3. Compresses all embedded models, WASM binaries, and JS libraries with Gzip
   and embeds them as Base64 `<script type="application/octet-stream">` blocks
   into a single offline HTML file (`Tarn-Offline.html`).

Usage:
  python scripts/build_offline.py --assets ./assets --out ./Tarn-Offline.html
"""

import argparse
import base64
import gzip
import json
import os
import tempfile
import numpy as np


def read_varint(buf, pos):
    res, shift = 0, 0
    while True:
        b = buf[pos]
        pos += 1
        res |= (b & 0x7F) << shift
        if not (b & 0x80):
            return res, pos
        shift += 7


def enc_varint(v):
    out = bytearray()
    while True:
        b = v & 0x7F
        v >>= 7
        if v:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def enc_field(fn, wt, payload):
    tag = enc_varint((fn << 3) | wt)
    if wt == 0:
        return tag + enc_varint(payload)
    if wt in (1, 5):
        return tag + payload
    if wt == 2:
        return tag + enc_varint(len(payload)) + payload
    raise ValueError(f"Unsupported wire type: {wt}")


def iter_fields(buf, start=0, end=None):
    if end is None:
        end = len(buf)
    pos = start
    while pos < end:
        t0 = pos
        tag, pos = read_varint(buf, pos)
        fn, wt = tag >> 3, tag & 7
        if wt == 0:
            val, pos = read_varint(buf, pos)
            yield fn, wt, val, buf[t0:pos]
        elif wt == 1:
            yield fn, wt, buf[pos : pos + 8], buf[t0 : pos + 8]
            pos += 8
        elif wt == 2:
            ln, pos = read_varint(buf, pos)
            yield fn, wt, (pos, pos + ln), buf[t0 : pos + ln]
            pos += ln
        elif wt == 5:
            yield fn, wt, buf[pos : pos + 4], buf[t0 : pos + 4]
            pos += 4


def keep_char(idx, total, s):
    if idx == 0 or idx == total - 1:
        return True
    for ch in s:
        cp = ord(ch)
        if (
            0x2E80 <= cp <= 0x9FFF
            or 0xAC00 <= cp <= 0xD7AF
            or 0x3040 <= cp <= 0x30FF
            or 0x3400 <= cp <= 0x4DBF
            or 0xF900 <= cp <= 0xFAFF
            or 0xFF00 <= cp <= 0xFFEF
            or 0x20000 <= cp <= 0x3FFFF
            or 0x1F000 <= cp <= 0x1FFFF
        ):
            return False
    return True


def prune_rec_model(rec_bytes, chars_list):
    if len(chars_list) <= 2000:
        return rec_bytes, chars_list
    orig_k = len(chars_list)
    kept_indices = np.array(
        [i for i, s in enumerate(chars_list) if keep_char(i, orig_k, s)], dtype=np.int64
    )
    kept_chars = [chars_list[i] for i in kept_indices]
    new_k = len(kept_chars)

    old_dim_msg = enc_field(1, 2, enc_field(1, 0, orig_k))
    new_dim_msg = enc_field(1, 2, enc_field(1, 0, new_k))

    def patch_init(buf, ts, te):
        tname = None
        for tfn, twt, tval, _ in iter_fields(buf, ts, te):
            if tfn == 8 and twt == 2:
                tname = buf[tval[0] : tval[1]].decode()
        if tname not in ("linear_8.w_0", "linear_8.b_0"):
            return None
        out = bytearray()
        for tfn, twt, tval, raw in iter_fields(buf, ts, te):
            if tfn == 1:
                if twt == 0:
                    out.extend(enc_field(1, 0, new_k if tval == orig_k else tval))
                elif twt == 2:
                    sub = bytearray()
                    p = tval[0]
                    while p < tval[1]:
                        d, p = read_varint(buf, p)
                        sub.extend(enc_varint(new_k if d == orig_k else d))
                    out.extend(enc_field(1, 2, bytes(sub)))
            elif tfn == 9 and twt == 2:
                arr_bytes = buf[tval[0] : tval[1]]
                if tname == "linear_8.w_0":
                    w = np.frombuffer(arr_bytes, dtype="<f4").reshape(-1, orig_k)
                    out.extend(enc_field(9, 2, np.ascontiguousarray(w[:, kept_indices]).tobytes()))
                else:
                    b = np.frombuffer(arr_bytes, dtype="<f4")
                    out.extend(enc_field(9, 2, np.ascontiguousarray(b[kept_indices]).tobytes()))
            else:
                out.extend(raw)
        return bytes(out)

    model_out = bytearray()
    for fn, wt, val, raw in iter_fields(rec_bytes):
        if fn == 7 and wt == 2:
            gs, ge = val
            graph_out = bytearray()
            for gfn, gwt, gval, graw in iter_fields(rec_bytes, gs, ge):
                if gfn == 1 and gwt == 2:
                    ns, ne = gval
                    nbytes = rec_bytes[ns:ne]
                    if b"Softmax.2" in nbytes:
                        continue
                    if b"Identity.210" in nbytes:
                        node_out = bytearray()
                        for nfn, nwt, nval, nraw in iter_fields(rec_bytes, ns, ne):
                            if nfn == 2 and nwt == 2 and rec_bytes[nval[0] : nval[1]] == b"p2o.pd_op.add.79.0":
                                node_out.extend(enc_field(2, 2, b"fetch_name_0"))
                            else:
                                node_out.extend(nraw)
                        graph_out.extend(enc_field(1, 2, bytes(node_out)))
                        continue
                    graph_out.extend(graw)
                elif gfn == 5 and gwt == 2:
                    patched = patch_init(rec_bytes, gval[0], gval[1])
                    graph_out.extend(enc_field(5, 2, patched) if patched is not None else graw)
                elif gfn in (12, 13) and gwt == 2:
                    vs, ve = gval
                    vbytes = rec_bytes[vs:ve]
                    if b"p2o.pd_op.add.79.0" in vbytes:
                        continue
                    if old_dim_msg in vbytes:
                        vi_out = bytearray()
                        for vfn, vwt, vval, vraw in iter_fields(rec_bytes, vs, ve):
                            if vfn == 2 and vwt == 2:
                                tp_out = bytearray()
                                for tfn, twt, tval, traw in iter_fields(rec_bytes, vval[0], vval[1]):
                                    if tfn == 1 and twt == 2:
                                        tt_out = bytearray()
                                        for xfn, xwt, xval, xraw in iter_fields(rec_bytes, tval[0], tval[1]):
                                            if xfn == 2 and xwt == 2:
                                                sh = rec_bytes[xval[0] : xval[1]].replace(old_dim_msg, new_dim_msg)
                                                tt_out.extend(enc_field(2, 2, sh))
                                            else:
                                                tt_out.extend(xraw)
                                        tp_out.extend(enc_field(1, 2, bytes(tt_out)))
                                    else:
                                        tp_out.extend(traw)
                                vi_out.extend(enc_field(2, 2, bytes(tp_out)))
                            else:
                                vi_out.extend(vraw)
                        graph_out.extend(enc_field(gfn, 2, bytes(vi_out)))
                    else:
                        graph_out.extend(graw)
                else:
                    graph_out.extend(graw)
            model_out.extend(enc_field(7, 2, bytes(graph_out)))
        else:
            model_out.extend(raw)
    return bytes(model_out), kept_chars


def round_fp16_mantissa(onnx_bytes):
    model_out = bytearray()
    for fn, wt, val, raw in iter_fields(onnx_bytes):
        if fn == 7 and wt == 2:
            gs, ge = val
            graph_out = bytearray()
            for gfn, gwt, gval, graw in iter_fields(onnx_bytes, gs, ge):
                if gfn == 5 and gwt == 2:
                    ts, te = gval
                    dtype, dims, raw_span = 0, [], None
                    for tfn, twt, tval, _ in iter_fields(onnx_bytes, ts, te):
                        if tfn == 1:
                            if twt == 0:
                                dims.append(tval)
                            elif twt == 2:
                                p = tval[0]
                                while p < tval[1]:
                                    d, p = read_varint(onnx_bytes, p)
                                    dims.append(d)
                        elif tfn == 2 and twt == 0:
                            dtype = tval
                        elif tfn == 9 and twt == 2:
                            raw_span = tval
                    if dtype == 1 and len(dims) >= 2 and raw_span and (raw_span[1] - raw_span[0]) >= 4096:
                        arr = np.frombuffer(onnx_bytes[raw_span[0] : raw_span[1]], dtype="<f4")
                        if np.all(np.isfinite(arr)) and np.max(np.abs(arr)) < 60000:
                            arr16 = arr.astype(np.float16).astype("<f4")
                            t_out = bytearray()
                            for tfn, twt, tval, traw in iter_fields(onnx_bytes, ts, te):
                                if tfn == 9 and twt == 2:
                                    t_out.extend(enc_field(9, 2, arr16.tobytes()))
                                else:
                                    t_out.extend(traw)
                            graph_out.extend(enc_field(5, 2, bytes(t_out)))
                            continue
                    graph_out.extend(graw)
                else:
                    graph_out.extend(graw)
            model_out.extend(enc_field(7, 2, bytes(graph_out)))
        else:
            model_out.extend(raw)
    return bytes(model_out)


REQUIRED_ASSETS = [
    "chars.json",
    "config.json",
    "det.onnx",
    "mammoth.browser.min.js",
    "model_quantized.onnx",
    "ort-wasm-simd-threaded.asyncify.mjs",
    "ort-wasm-simd-threaded.asyncify.wasm",
    "pdf.min.mjs",
    "pdf.mjs",
    "pdf.worker.min.mjs",
    "rec.onnx",
    "runtime.mjs",
    "tokenizer.json",
    "tokenizer_config.json",
    "transformers@4.3.2",
    "xlsx.mjs",
    "zip.mjs",
    "zxing.mjs",
    "zxing.wasm",
]


def main():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser()
    ap.add_argument("--shell", default=os.path.join(repo_root, "src", "tarn-shell.html"))
    ap.add_argument("--assets", default=os.path.join(repo_root, "assets"))
    ap.add_argument("--out", default=os.path.join(repo_root, "Tarn-Offline.html"))
    args = ap.parse_args()

    shell = open(args.shell, "r", encoding="utf-8").read()
    chars_raw = json.load(open(os.path.join(args.assets, "chars.json"), "r", encoding="utf-8"))
    rec_raw = open(os.path.join(args.assets, "rec.onnx"), "rb").read()
    det_raw = open(os.path.join(args.assets, "det.onnx"), "rb").read()

    print("Optimizing OCR models (European vocab pruning + FP16 mantissa rounding)...")
    rec_pruned, chars_pruned = prune_rec_model(rec_raw, chars_raw)
    rec_opt = round_fp16_mantissa(rec_pruned)
    det_opt = round_fp16_mantissa(det_raw)
    chars_opt = json.dumps(chars_pruned, ensure_ascii=False).encode("utf-8")

    overrides = {
        "chars.json": chars_opt,
        "rec.onnx": rec_opt,
        "det.onnx": det_opt,
    }

    with open(args.out, "w", encoding="utf-8", newline="\n") as out:
        out.write(shell)
        for name in REQUIRED_ASSETS:
            raw = overrides[name] if name in overrides else open(os.path.join(args.assets, name), "rb").read()
            gz = gzip.compress(raw, compresslevel=6, mtime=0)
            b64 = base64.b64encode(gz).decode("ascii")
            out.write(f'<script type="application/octet-stream" id="data-{name}">{b64}</script>\n')
            print(f"  Embedded {name:40s} raw={len(raw):11,d} -> gz={len(gz):10,d}")
        out.write("</html>\n")

    print(f"Done! Wrote {args.out} ({os.path.getsize(args.out) / 1024 / 1024:.2f} MiB)")


if __name__ == "__main__":
    main()
