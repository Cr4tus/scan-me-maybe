# QR code generator with Next.js, FastAPI and AWS S3

A web form that turns a URL into a QR code. A Next.js front-end sends the URL to a FastAPI back-end, which draws the code, uploads the PNG to an AWS S3 bucket and returns its address for the page to show.

This is a small learning project for Docker, Docker Compose and GitHub Actions. It has no automated tests, and uploaded images are publicly readable.

## Layout

- `nextjs-front-end/`: the Next.js app. The form calls the API from a server action.
- `python-fastapi-s3aws-api/`: the API, with one endpoint, `POST /generate-qr/?url=...`.
- `docker-compose.yml` and `Makefile`: build and run both containers.
- `.github/workflows/`: on a push to `main` that changes either app, builds both images and pushes them to Docker Hub as [cr4tus/devops-back-end](https://hub.docker.com/r/cr4tus/devops-back-end) and [cr4tus/devops-front-end](https://hub.docker.com/r/cr4tus/devops-front-end). The published images can be older than the code here.

## Configuration

You need an S3 bucket and an access key for a user that may upload to it.

1. The API uploads with the `public-read` ACL, so the bucket must have ACLs enabled and must not block public ACLs. The user needs `s3:PutObject` and `s3:PutObjectAcl`.
2. Copy `python-fastapi-s3aws-api/.env.example` to `python-fastapi-s3aws-api/.env.local` and fill in the key and bucket name.
3. In `nextjs-front-end/next.config.mjs`, replace `cr4tus-qr-code-images.s3.amazonaws.com` with `<your-bucket>.s3.amazonaws.com`. Next.js only loads images from hosts listed there.

## Run with Docker Compose

```bash
docker compose up --build
```

Then open http://localhost:3000. These Docker commands were not run when this README was last updated. The same applies to the `make` targets `build-back-end`, `build-front-end` and `run-both`.

## Run without Docker

The API needs Python 3.11, the version its Dockerfile uses. The pinned `pillow` does not install on Python 3.14 or newer. The commands below were checked on a newer Python with a newer `pillow` and stubbed AWS calls, not on 3.11 against a real bucket.

```bash
cd python-fastapi-s3aws-api
python3.11 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn --app-dir ./app main:app --port 8000
```

In a second terminal, start the front-end with Node.js and Yarn:

```bash
cd nextjs-front-end
yarn install --frozen-lockfile
API_URL=http://localhost:8000/generate-qr/ yarn dev
```

## License

[MIT](LICENSE)
