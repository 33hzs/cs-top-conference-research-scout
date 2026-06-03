# Adapter Live Smoke Report

This is a small adapter-assisted smoke sanity check for the v0.3.0-pre adapter MVP. It is not a research demo and not a publication-ready literature review.

No PPTX was generated. No `examples/demo_outputs/` files were modified.

## Summary

| Paper | Adapter used | Source URL | Verification status | Verified fields | Uncertain fields | Expectation | Result |
|---|---|---|---|---|---|---|---|
| ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems | acl | https://aclanthology.org/2024.naacl-long.20/ | verified | title, year, venue, paper_type, acl_url | code | Verified ACL-family venue/page metadata from ACL Anthology. | matched |
| Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection | openreview | https://openreview.net/forum?id=hSyW5go0v8 | verified | title, venue, status, openreview_url | code | Verified only because OpenReview exposed explicit ICLR 2024 oral status. | matched |
| M3T: Three-Dimensional Medical Image Classifier Using Multi-Plane and Multi-Slice Transformer | cvf | https://openaccess.thecvf.com/content/CVPR2022/html/Jang_M3T_Three-Dimensional_Medical_Image_Classifier_Using_Multi-Plane_and_Multi-Slice_Transformer_CVPR_2022_paper.html | verified | title, year, venue, paper_type, cvf_url | code | Verified only because the CVF URL context is a CVPR 2022 main proceedings page. | matched |
| BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models | dblp | https://dblp.org/rec/conf/nips/Thakur0RSG21 | partially_verified | title, year, venue, dblp_url | paper_type, acceptance_status, oral_poster_spotlight, code | DBLP metadata only; no code reproducibility claim; OpenReview lookup failure preserved. | matched with warning |
| Retrieval-Augmented Generation for Large Language Models: A Survey | arxiv | http://arxiv.org/abs/2312.10997v5 | preprint_only | title, authors, arxiv_url | accepted_status, venue, paper_type | Must remain preprint_only and never become accepted. | matched |

## Provenance Notes

### LIVE-ARES: ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems
- `acl` at https://aclanthology.org/2024.naacl-long.20/: ACL Anthology verifies ACL-family venue/page metadata. Findings and demo tracks remain explicitly labeled.
- Verification notes: acl: ACL Anthology official page verifies ACL-family paper metadata and type.

### LIVE-SELF-RAG: Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection
- `openreview` at https://openreview.net/forum?id=hSyW5go0v8: OpenReview acceptance is verified only when status/venue explicitly says accepted, poster, oral, or spotlight.
- Verification notes: openreview: OpenReview status/venue text explicitly indicates accepted/poster/oral/spotlight status.

### LIVE-M3T: M3T: Three-Dimensional Medical Image Classifier Using Multi-Plane and Multi-Slice Transformer
- `cvf` at https://openaccess.thecvf.com/content/CVPR2022/html/Jang_M3T_Three-Dimensional_Medical_Image_Classifier_Using_Multi-Plane_and_Multi-Slice_Transformer_CVPR_2022_paper.html: CVF verifies accepted main proceedings only when page context is CVPR/ICCV/ECCV main proceedings, not workshop pages.
- Verification notes: cvf: CVF Open Access main proceedings page verifies accepted CVPR/ICCV/ECCV paper status.

### LIVE-BEIR: BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models
- `dblp` at https://dblp.org/rec/conf/nips/Thakur0RSG21: DBLP record XML verifies bibliographic metadata; it is not full official proceedings proof when venue context is ambiguous.
- Verification notes: dblp: DBLP verifies CS bibliographic metadata but does not by itself prove full official proceedings context when ambiguous.
- Adapter warnings: `[{"category": "source_unavailable", "message": "openreview HTTP error 404: https://api2.openreview.net/notes?id=wCu6T5xFjeJ", "source_name": "openreview"}]`

### LIVE-ARXIV-ONLY: Retrieval-Augmented Generation for Large Language Models: A Survey
- `arxiv` at http://arxiv.org/abs/2312.10997v5: arXiv is preprint-only support; it cannot verify conference acceptance.
- Verification notes: arxiv: arXiv verifies preprint metadata only and must never be used to verify accepted conference status.

## Behavior Checks

- ARES: ACL Anthology direct lookup verifies ACL-family page metadata after the ACL title parser fallback.
- Self-RAG: OpenReview verification uses explicit `ICLR 2024 oral` status and no longer treats historical raw invitation text as rejection.
- M3T: CVF direct page lookup verifies only clear CVPR main proceedings context.
- BEIR: DBLP XML lookup verifies bibliographic metadata only; OpenReview API lookup failed and was preserved as a warning.
- arXiv-only: arXiv metadata is labeled `preprint_only`; it is not upgraded to accepted conference status.

## Known Live-Smoke Caveats

- ACL title search returned zero records, so direct ACL Anthology URL lookup was used.
- CVF search endpoint returned 404 for the title query, so direct CVF page lookup was used.
- DBLP search API had intermittent unavailable responses; direct DBLP XML lookup worked for BEIR.
- OpenReview lookup for the older BEIR URL returned 404 in the v0.3.0-pre adapter path, so DBLP was used as the trusted metadata source.
- One broad enrichment command wrote its output but exceeded the tool timeout; the canonical smoke result is `adapter_live_smoke_records.json`.
- No code repository reproducibility claims were made.
