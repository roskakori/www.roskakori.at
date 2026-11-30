# www.roskakori.at

This is the [Zensical](https://zensical.org/) source code for the homepage of
Thomas Aglassinger.

## Set up

Install [uv](https://docs.astral.sh/uv/) and set up the environment:

```bash
cd $WORKSPACE/www.roskakori.at
sh scripts/setup_project.sh
```

Run the development server, which rebuilds changed files:

```bash
sh scripts/run_server.sh
```

Open http://127.0.0.1:5006/ in a browser. Edit the Markdown files in `docs/`.
Set `DEV_ADDR` to another `host:port` if the default address is in use.
Fenced code blocks with a language identifier are highlighted using Pygments.

Build the site into `site/` with `uv run zensical build --clean`.

## Deployment

Build a clean copy for deployment:

```bash
sh scripts/deploy.sh
```

Then manually upload the files in `/tmp/roskakori.at` to the web server.
The script does not perform the upload.
