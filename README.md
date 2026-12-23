# Latest posts of public Instagram profiles

A short, standard-library Python script. It runs the Apify Actor
[`johnveds15/instagram-public-posts`](https://apify.com/johnveds15/instagram-public-posts)
(I built it), which reads Instagram's public profile embed, then sorts the posts by likes. No Instagram login.

```bash
export APIFY_TOKEN=...          # your own token, from the Apify console
python3 latest_posts.py nasa natgeo
```

## Output from a run on 2026-12-23 (first three rows)

```
nasa         2026-12-17  likes 512397  comments 2623  https://www.instagram.com/p/DhDfBOmjwUS/
nasa         2026-12-22  likes 390607  comments 1809  https://www.instagram.com/p/DhQo1NFjCwr/
nasa         2026-12-18  likes 385574  comments 1219  https://www.instagram.com/p/DhGd-I6Dw11/
```

## What it cannot do

- Only the 6 latest posts per profile, which is what Instagram shows without a login.
- No hashtags, private profiles, stories, comment text or post history.
- Instagram can change or block that page at any time; the run then fails and says which profiles returned nothing.

The Actor charges per post returned ($1 per 1,000 posts at the time of writing; check the Store page for the current price).
