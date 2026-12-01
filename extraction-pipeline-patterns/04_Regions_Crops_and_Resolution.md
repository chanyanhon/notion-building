# 4. Regions, Crops and Resolution

Navigation: Previous: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[Home]] | Next: [[5. Prompts and Hints: What Works and What Does Not]]

---

**Time:** 8 minutes (5 minutes in the core path).
**Say this:** "A crop is a fraction of the page, not a piece of the content. The same box covers different content when the layout or the page shape changes. So a crop that works on the reported document can be wrong on another layout, and when the second lane is allowed to return null, that miss is not silent any more: it is an empty value, often with HIGH confidence. Check every layout, and look at the crop, not at the wording."

## What the segmenter can do

The segmenter turns a page into one or more images before the model sees them. Its configuration is the `layout` key of a profile (the `SegmentConfig` class in `pdf_segmenter.py`).

| Setting | Meaning | Default in code |
|---|---|---|
| `rows`, `cols` | Grid mode: a uniform grid | 1 row, 2 columns |
| `overlap` | Fractional overlap between grid neighbours (0.0 to 0.5) | 0.10 |
| `dpi` | Resolution used to render the page | 200 |
| `custom_regions` | Named boxes in normalised page coordinates (x0, y0, x1, y1, each 0 to 1) | none |
| `region_dpi` | Optional per-region DPI | none; honoured only in the multipage mode |

Two modes:
- **Grid mode** when there are no custom regions.
- **Custom region mode** when custom regions are present. Then rows, columns and overlap are ignored and there is one segment per region.

A feature-config setting `segmentation_mode` chooses how pages are walked: `spatial` (the default) or `per_form_page`, which needs custom regions with page-prefixed ids and is used by one product line only. Whole-page profiles have an empty `layout`: the page goes to the model as one image per page, and a DPI field on such a profile is not the lever it appears to be (in one documented experiment a DPI change on a whole-page profile moved nothing, because the setting was not wired into that path; always confirm in the run log).

Today's bundled profiles show typical choices: a treatment-status form with two bands of the page at 300 DPI (the top band reaches down to 0.62 of the page height and the bottom band starts at 0.30, so they overlap); a second lane for a claim form with five small boxes at 300 DPI; a second lane for a medical form with several narrow bands at 300 DPI. The number of crops changes with every ticket; count them in the current profile before you quote it.

## Why a crop beats a wording

A crop does two things a hint cannot:
1. It changes the resolution of what the model sees. A mark, a thin stroke or a cursive digit that is a few pixels wide on a full page can be clear in a 300 DPI crop.
2. It removes distractors: the neighbouring text, stamps and form art that confuse the reading.

**Case AC (one case).** A cursive digit in a date of birth was misread in about half of the runs on the whole-page lane. Hints and era conversion cannot repair a misperception. A small second lane with one 300 DPI crop read it correctly in all 20 runs of that test. The crop was the lever.

## The cost

A crop is one more model call. Lane A and Lane B run concurrently, so the combined wall time is about the slower lane, not the sum; calls inside a lane are limited by a concurrency setting (`max_concurrent_segments`; check its current value). The cost is therefore model calls and, for higher DPI, image size and tokens. A hybrid that put a full-page 300 DPI region inside the focus lane was rejected in one measurement because latency about doubled while exact accuracy did not improve. Rule of thumb: crop only the fields that are resolution-bound.

## How a crop fails

| Failure | What you see | Typical cause | Case |
|---|---|---|---|
| Band edge too tight | Empty values, often with HIGH confidence, on some documents only | The field sits higher or lower on another layout variant | Case G, Case Z |
| Crop cuts the helper text | The model gets a value wrong although the hint is correct | The crop clips the line the hint tells the model to use | Case AD |
| Fixed ratio on a different page shape | Wrong values on one image size, right on others | A crop is a fraction of the page, so a different aspect ratio shows different content | Case AH |
| Crop includes form art | A printed frame is read as a mark, a false value appears | The box covers an empty printed circle or frame | Case V |
| Crop completes leftover ink | A plausible but invented value over an erased area | The model fills what it cannot read | Case V |
| Crop covers only one layout | One layout is read, the other is empty | Layout variants place the same field differently | Case Z |

The first row is the most important, and it is the empty-versus-wrong signature.

**The empty-versus-wrong signature.** When the second lane's null replaces a correct whole-page value, the visible result is an empty field. Wrong reads scatter across documents. Empty reads cluster on one layout variant. If the empty predictions cluster on one layout suffix or one scan type, suspect a crop edge before you suspect the model. The old merge hid this by keeping the whole-page value; the current merge makes the miss loud, which is better for the owner and harder for the engineer who just added the lane.

## Case Z: one edge, one layout variant

A treatment-status form exists in an old and a new layout with mutually exclusive field sets. Regions were calibrated on the new layout. On the old layout the admission table sat higher and the predictions were EMPTY, not wrong. The bottom band's top edge moved from 0.42 to 0.30 (the current value in the bundled profile is 0.30) and exact accuracy rose from 90.1 to 91.3 percent in that experiment. The lesson: look at the full comparison table split by layout; the pattern is invisible in the average.

## Case G: the table that sat higher

In production an outpatient table field came back empty with HIGH confidence on one document. The trace showed the crop height was 733 pixels, too small to contain the table, which on this layout sat higher than the band's top edge. The top edge was moved from 0.66 to 0.55 of the page height (the current value is 0.55), the crop grew to 1540 pixels, and the document read correctly. This was config only, and the profile item came from the database, so no build was needed. A parity test now asserts that both known layouts fall inside the band.

## Case AD: one number

A claimant name field came back one character wrong and LOW. The second lane's crop cut off the top of the helper line that the hint steps depend on. The fix was one number: the crop's top edge from 0.29 to 0.26 of the page height, hint unchanged. On the reported document the full pipeline went from 0 of 5 to 24 of 25 in the test, and a probe went from 0 of 8 to 8 of 8. No field got worse on the other documents. Several hint rounds on the same field had given less. When a hint step depends on something, check that the crop contains it.

## How to verify a crop

1. Read the trace: the segmenter logs the size of each crop and the per-crop timing.
2. Render the crop for the reported document and for a document of every layout variant. Look at them.
3. Run the probe on the target field in the control arm (at least 8 runs; page 7).
4. Run the matrix with staged repeats on the frozen set and the reported-case pack.
5. Add a parity test that asserts all known layouts fall inside the band.
6. Cross-tabulate empty-versus-wrong by layout.

```mermaid
flowchart TD
  S[Field empty or wrong after a crop] --> Q1{Empty values cluster on one layout?}
  Q1 -->|yes| E1[Render crops for each layout, widen the band edge]
  Q1 -->|no| Q2{Is the helper text inside the crop?}
  Q2 -->|no| E2[Move the edge so the crop contains it]
  Q2 -->|yes| Q3{Different page shape or form art?}
  Q3 -->|yes| E3[Narrow the scope or add a hint about form art]
  Q3 -->|no| E4[Probe the field; consider a model limit]
```

## Resolution limits

Crops do not fix everything. Beyond roughly 4 percent shift, 10 percent zoom or 2 degrees of rotation, a field can still fail (preprocessing scope, from a project note). Different print variants not covered by a crop are an open item, not a surprise. Review boxes used to show LOW fields to a reviewer are separate from the extraction crops, and they are deliberately coarse.

## Key takeaways

1. A crop is a page fraction: it changes what the model sees, and it fails when the layout or page shape differs.
2. A crop is the lever for resolution-bound fields (marks, thin strokes, digits) and costs extra model calls, not wall time when run in parallel.
3. Empty values that cluster on one layout are the signature of a crop edge problem.
4. Check that the crop contains what the hint tells the model to use; one coordinate can beat several hint rounds.
5. Verify every layout, with rendered crops and a parity test, before you ship a band.

---

Related: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix E: Lever Decision Rules]]

Navigation: Previous: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[Home]] | Next: [[5. Prompts and Hints: What Works and What Does Not]]
