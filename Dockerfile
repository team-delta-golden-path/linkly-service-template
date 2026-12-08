# SMOKE TEST - minimal image to exercise the shared build workflow.
FROM alpine:3.23
RUN apk upgrade --no-cache
RUN adduser -D -u 10001 app
COPY app/ /srv/
USER 10001
EXPOSE 8080
CMD ["httpd", "-f", "-p", "8080", "-h", "/srv"]
