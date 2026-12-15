# December 2026 boost Shorts (built Dec 2, 2026)
Why: Facebook limited his reach until March (false "inauthentic engagement" flag), so he asked for more content on
YouTube, TikTok, Instagram and Threads, in the style that performs best.
- Style: the quick-hook format (face cover, big hook from frame 1, payoff line). In Nov, 3 PM quick hooks averaged ~94 YouTube
  views vs 46-68 for other slots. Songs = his top songs by views. All hooks are new.
- 40 Shorts: 11 AM daily Dec 3-31 (X01-X29) + 6:30 PM daily Dec 21-31 (E01-E11), filling the hole left when the 12 PM story slot ends Dec 13.
  11 AM is one of Instagram's best hours for this account (Metricool best-time data).
- Providers listed YouTube, TikTok, Instagram, Threads (his priority order).
- Files: plan.py -> resolve.py (cuts.json) -> render.py (shorts/qx/) -> gen_posts.py (posts.json). days.json = dates. sched_log.tsv = Metricool ids.
- Covers: older song covers need qh/covers4x (ESRGAN). Never run two render.py at once (they overwrite each other's temp files).
