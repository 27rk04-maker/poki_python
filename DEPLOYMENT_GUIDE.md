# Pokémon Explorer Deployment Guide

This project is prepared for deployment to most cloud platforms.

## Option 1: Vercel (Recommended)
1. **GitHub**: Push this entire project folder to a new repository on your GitHub.
2. **Launch Vercel**: Go to [vercel.com/new](https://vercel.com/new) in Chrome (where you are logged in).
3. **Import**: Select your GitHub repository.
4. **Deploy**: Click **Deploy**. Vercel will automatically detect the `vercel.json` and deploy it as a Serverless Function.
5. **Success**: Once done, you'll get a production URL.


## Option 2: Docker Deployment
1. Install [Docker](https://www.docker.com/).
2. Run `docker build -t pokemon-explorer .`
3. Run `docker run -p 5000:5000 pokemon-explorer`
4. Access at `http://localhost:5000`.

## Option 3: Heroku
1. Install Heroku CLI.
2. Run `heroku login` and `heroku create`.
3. Add a `Procfile` (if not using Docker): `web: python app.py`
4. Run `git push heroku main`
