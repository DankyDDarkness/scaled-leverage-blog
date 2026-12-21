# Scaled Leverage guides

The posts behind scaledleverage.com/blog.

- `posts/` holds one Markdown file per post. A post goes live on its `date_published` (New York time).
- `assets/` holds the images for each post.
- `docs/` is the built copy that the website reads, served by GitHub Pages.

To publish a change, rebuild and push:

```
python tools/build_blog.py . docs
```
