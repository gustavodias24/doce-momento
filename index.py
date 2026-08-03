import os

from flask import Flask, Response, render_template, request
from werkzeug.middleware.proxy_fix import ProxyFix


def create_app() -> Flask:
    app = Flask(__name__)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    app.config.update(
        WHATSAPP_URL=os.getenv("WHATSAPP_URL", "https://wa.me/c/5511959742586"),
        MAPS_URL=os.getenv("MAPS_URL", "https://maps.app.goo.gl/a3a61mCmdVeEzWYW9?g_st=awb"),
        INSTAGRAM_URL=os.getenv(
            "INSTAGRAM_URL",
            "https://www.instagram.com/docemomento_by_mayumi?igsh=MjV5anRoc3dpbmpp",
        ),
        FACEBOOK_URL=os.getenv(
            "FACEBOOK_URL", "https://www.facebook.com/share/1LKVW39X65/"
        ),
    )

    @app.get("/")
    def index():
        return render_template(
            "index.html",
            whatsapp=app.config["WHATSAPP_URL"],
            maps=app.config["MAPS_URL"],
            instagram=app.config["INSTAGRAM_URL"],
            facebook=app.config["FACEBOOK_URL"],
        )

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/robots.txt")
    def robots():
        content = f"User-agent: *\nAllow: /\nSitemap: {request.url_root}sitemap.xml\n"
        return Response(content, mimetype="text/plain")

    @app.get("/sitemap.xml")
    def sitemap():
        content = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            f"<url><loc>{request.url_root}</loc><changefreq>weekly</changefreq>"
            "<priority>1.0</priority></url></urlset>"
        )
        return Response(content, mimetype="application/xml")

    @app.after_request
    def add_security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; "
            "img-src 'self' data:; "
            "style-src 'self'; "
            "script-src 'self'; "
            "font-src 'self'; "
            "base-uri 'self'; "
            "form-action 'self'; "
            "frame-ancestors 'self'"
        )
        if request.is_secure:
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        return response

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)
