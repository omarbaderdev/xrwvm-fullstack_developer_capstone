# Best Cars Dealership: Full Stack Application

**Repository name:** xrwvm-fullstack_developer_capstone
**Project name:** Best Cars Dealership (Full Stack Developer Capstone)
**Author:** omarbaderdev

## About the project

Best Cars is a full stack web application for a car dealership network. Customers can browse dealerships, filter them by state, read reviews with their sentiment, and post their own reviews after signing in.

## Tech stack

- **Django (Python):** user management (register, login, logout), car make and model data, and proxy endpoints to the backend services
- **React:** Login, Register, Dealers, Dealer details and Post Review pages
- **Node.js, Express and Mongoose with MongoDB:** dealership and review data served through REST endpoints (Dockerized)
- **Sentiment analyzer microservice:** deployed on IBM Cloud Code Engine
- **Docker and Kubernetes:** containerized Django app deployed to a Kubernetes cluster
- **HTML, CSS and Bootstrap:** static About Us, Contact Us and Home pages

## Main features

- About Us and Contact Us static pages
- User registration, login and logout
- CarMake and CarModel models with an admin interface
- Dealers list with a filter by state
- Dealer details page with reviews and sentiment analysis
- Post review page for authenticated users
- Dockerfile and Kubernetes deployment

## Project structure

```
server/
  database/      Node/Express/Mongo backend (app.js, Docker files)
  djangoapp/     Django app (models, views, urls, restapis)
  djangoproj/    Django project settings and URLs
  frontend/      React app and static HTML pages
  Dockerfile
  entrypoint.sh
  deployment.yaml
```

## Running locally

1. Start the backend: `cd server/database`, then `docker build . -t nodeapp` and `docker-compose up`
2. Build the frontend: `cd server/frontend`, then `npm install` and `npm run build`
3. Run Django: `cd server`, then `python3 manage.py makemigrations`, `python3 manage.py migrate --run-syncdb` and `python3 manage.py runserver`
4. Set `backend_url` and `sentiment_analyzer_url` in `server/djangoapp/.env`

## License

Based on the IBM Full Stack Developer Capstone project skeleton, licensed under Apache 2.0.
