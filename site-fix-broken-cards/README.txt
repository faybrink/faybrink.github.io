FIX: broken blog cards + a daily missing-post check
Push before 6 AM Monday, Dec. 14.

1. REMOVES 20 BROKEN CARDS
These December posts have cards on your blog page, feed and sitemap, but their
pages were never uploaded. This takes those entries out so nothing links to a
missing page. Each one comes back as its post gets written and queued.

Dec. 6 divorce final before Dec. 31 | Dec. 8 builder 7/6 ARM | Dec. 9 closing in
December deductions | Dec. 10 MD Anderson expansion | Dec. 11 2027 loan limits |
Dec. 13 winter freeze outlook | Dec. 15 Katy hospital expansion | Dec. 16 H-1B/J-1
physician mortgage | Dec. 17 top-selling MPCs | Dec. 18 alimony/child support
mortgage income | Dec. 20 2027 COLA/Medicare/HECM | Dec. 22 insurance renewal |
Dec. 23 Grand Parkway/FM 529 | Dec. 24 NYE/Christmas break | Dec. 25 Galveston |
Dec. 26 gray divorce | Dec. 27 HECM for purchase | Dec. 29 no tax on overtime |
Dec. 30 2027 property tax bills | Dec. 31 black-eyed peas

2. ADDS A CHECK FOR MISSING POSTS
.github/scripts/check_pages.py, plus a new workflow (check-pages.yml) and one
added step at the end of scheduled-publish.yml. On every push and after every
morning publish, it confirms each card, feed item and sitemap entry, live or
queued, has a real page. If one doesn't, the run fails and GitHub emails you.
It never blocks publishing.

Nothing else changed: no posts, covers or other pages. Your Monday wealth posts
(Dec. 14, 21, 28, Jan. 4) still publish on schedule.

TO APPLY
1. In GitHub Desktop, click Fetch origin, then Pull, so your folder matches GitHub.
2. Copy everything in this folder (except this README) into your
   faybrink.github.io folder. Keep the paths, including the hidden .github
   folder, and replace the files.
3. Commit and push. Within a minute or two, the Actions tab on GitHub should show
   "Check for missing blog posts" with a green check.
