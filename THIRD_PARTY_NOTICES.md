# Third-Party Licenses & Model Notices

Die Einzeldatei `Tarn-Offline.html` bündelt alle für die lokale Offline-Ausführung benötigten KI-Modelle und WebAssembly-/JavaScript-Bibliotheken. Sämtliche eingebetteten Komponenten stehen unter freien, permissiven Open-Source-Lizenzen (**Apache-2.0**, **MIT**, **BSD-2-Clause**).

---

## 1. Eingebettete KI-Modelle

### 1.1 `syntriq/tarn-german-pii-base` (NER-Modell)
- **Urheber:** Syntriq GmbH ([Hugging Face](https://huggingface.co/syntriq/tarn-german-pii-base) · [GitHub `Syntriq-GmbH/tarn`](https://github.com/Syntriq-GmbH/tarn))
- **Lizenz:** Apache License 2.0
- **Basismodell:** [`GeistBERT/GeistBERT_base`](https://huggingface.co/GeistBERT/GeistBERT_base) (**MIT License**)
- **Trainingsdaten-Hinweis lt. Modellkarte:** Ausschließlich auf synthetischen Daten trainiert (19 deutsche PII-Entitätstypen mit Microsoft-Presidio-kompatiblen Labels).
- **Modifikationshinweis (Apache-2.0 § 4(b)):** Die Modellgewichte (`model_quantized.onnx`, `tokenizer.json`, `config.json`) werden unverändert verwendet und Gzip-komprimiert eingebettet. Das Browser-Anwendungskonzept aus `Syntriq-GmbH/tarn` wurde um 2D-Layout-/Spalten-Sortierung, parallele Web-Worker, hybride OCR-Frühfilterung, zusätzliche deutsche Geschäfts-/Rechnungsregeln (Firma, USt-ID, BIC, Beleg-/HRA-Nummern, Mod-97-IBAN), Einzel-Treffer-Steuerung und vollständige DOCX-Kopf-/Fußzeilen-Extraktion erweitert.

### 1.2 `PP-OCRv6 Small` (`det.onnx`, `rec.onnx`, `chars.json` – OCR-Modelle)
- **Urheber:** PaddlePaddle Authors ([GitHub `PaddlePaddle/PaddleOCR`](https://github.com/PaddlePaddle/PaddleOCR))
- **Lizenz:** Apache License 2.0
- **Modifikationshinweis (Apache-2.0 § 4(b)):**
  1. In `rec.onnx` (`linear_8.w_0`, `linear_8.b_0`) und `chars.json` wurde das Ausgabevokabular von `18.710` multilingualen/CJK-Klassen auf `1.755` europäische/lateinische Zeichen, Ziffern, Währungs- und Sonderzeichen reduziert.
  2. Der abschließende `Softmax`-Knoten in `rec.onnx` wurde entfernt, da das CTC-Greedy-Decoding direkt auf den Roh-Logits (`argmax`) arbeitet.
  3. Mehrdimensionale `float32`-Gewichtstensoren (`≥ 1024` Elemente) in `det.onnx` und `rec.onnx` wurden verlustarm auf IEEE-754-`float16`-Mantissengenauigkeit gerundet und anschließend Gzip-komprimiert eingebettet.

---

## 2. Eingebettete JavaScript- & WebAssembly-Bibliotheken

| Komponente | Version | Urheber | Lizenz |
|---|---|---|---|
| `@huggingface/transformers` | 4.3.2 | Joshua Lochner & Hugging Face Inc. | Apache-2.0 |
| `onnxruntime-web` (`runtime.mjs`, `ort-wasm-simd-threaded.asyncify`) | 1.31.0 | Microsoft Corporation | MIT |
| `PDF.js` (`pdf.min.mjs`, `pdf.worker.min.mjs`) | 4.x / 5.x | Mozilla Foundation | Apache-2.0 |
| `pdf-lib` (`pdf.mjs`, inkl. `tslib`) | 1.17.1 | Andrew Dillon / Microsoft Corp. | MIT / 0BSD |
| `mammoth.js` (`mammoth.browser.min.js`) | 1.x | Michael Williamson | BSD-2-Clause |
| `SheetJS Community Edition` (`xlsx.mjs`) | 0.20.3 | SheetJS LLC | Apache-2.0 |
| `fflate` (`zip.mjs`) | 0.8.2 | Arjun Barrett | MIT |
| `zxing-wasm` / `zxing-cpp` (`zxing.mjs`, `zxing.wasm`) | 3.1.9 | Sec-ant & ZXing-C++ Contributors | MIT / Apache-2.0 |

---

## 3. Vollständige Lizenztexte (MIT & BSD-2-Clause)

Der vollständige Text der **Apache License, Version 2.0** befindet sich in der Datei [`LICENSE`](./LICENSE).

### MIT License (für `GeistBERT`, `onnxruntime-web`, `pdf-lib`, `fflate`, `zxing-wasm`)

```text
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### BSD 2-Clause License (für `mammoth.js`, Copyright (c) 2013, Michael Williamson)

```text
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```
