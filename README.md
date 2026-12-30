# Apache HTTP Server in Docker on RHEL

Deploy the official Apache HTTP Server image on RHEL 10 and verify the response.

## Prerequisites

Docker Engine must be running, internet access must be available, and port 8082 must be free.

## Step 1: Check Docker

```bash
docker --version
```

![Docker version](screenshots/01-docker-version.png)

## Step 2: Pull Apache

```bash
docker pull httpd:2.4
```

![Apache image pulled](screenshots/02-pull-apache.png)

## Step 3: Start Apache

```bash
docker run -d --name lab-apache -p 127.0.0.1:8082:80 httpd:2.4
```

This runs Apache in the background and maps RHEL localhost port 8082 to container port 80.

![Container started](screenshots/03-start-container.png)

## Step 4: Inspect running containers

```bash
docker ps
```

![Running containers](screenshots/04-running-containers.png)

## Step 5: Verify HTTP

```bash
curl -I http://localhost:8082
```

Expect HTTP 200 OK and an Apache server header. Open http://localhost:8082 in the RHEL browser to view the default page.

![Apache HTTP response](screenshots/05-http-verification.png)

## Inspect and clean up

```bash
docker logs lab-apache
docker stop lab-apache
docker rm lab-apache
```

If the name or port is already in use, inspect existing containers before changing them. This lab uses the default Apache configuration and binds only to localhost.

## PDF

See [the illustrated walkthrough](RHEL-Docker-Apache-Walkthrough.pdf).
