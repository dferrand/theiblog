# The i blog

Hugo technical blog. Production: https://dferrand.github.io/theiblog/

## Local development

Install Hugo extended 0.147.3, then:

```sh
git submodule update --init --recursive
hugo server
```

Build and validate production output:

```sh
hugo --minify --cleanDestinationDir
python3 scripts/check-site.py
```

## Publishing

In repository Settings > Pages, select GitHub Actions as the source.
Pull requests build and validate the site; pushes to main deploy it.
Do not commit generated public/ files. Keep existing article filenames and dates to preserve URLs.

The previous domain thei.blog is not configured by this change. If it is still owned, configure it separately to preserve old inbound links.
