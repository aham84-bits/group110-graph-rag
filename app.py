"""Local demonstration. Run with python app.py."""

from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit, parse_qs
from html import escape
from rag import ask


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlsplit(self.path).query).get("q", [""])[0].strip()
        page = (
            """<!doctype html><meta charset=utf-8><title>Grain policy • Group 110</title>
<style>body{margin:4% auto;max-width:900px;background:#f5f5ee;color:#143930;font:17px/1.5 system-ui}article,aside{background:white;padding:16px 25px;margin:14px 0;border-left:5px solid #247262}aside{background:#dfeee5}input,button{font:inherit;padding:10px}input{width:75%}button{background:#16483e;color:white}small,a{color:#32655b}h1{margin:4px 0 20px}</style>
<small>GROUP 110 &nbsp; / &nbsp; VECTOR-ONLY RAG &nbsp; / &nbsp; 2022–2025</small><h1>Grain trade and food security</h1>
<form><input required name=q placeholder="When did India lift the ban on broken rice?" value=\""""
            + escape(q)
            + '"><button>Ask</button></form>'
        )
        if q:
            try:
                r = ask(q)
                page += (
                    "<aside>Answer • verify against the excerpts<h2>"
                    + escape(r["answer"])
                    + "</h2></aside>"
                )
                for hit in r["evidence"]:
                    label = (
                        "Context"
                        if hit["chunk_id"] in r["context_ids"]
                        else "Retrieved"
                    )
                    page += f"""<article>{label} · <a href="{escape(hit['url'])}#page={hit['page']}">{hit['source_id']} · PDF p. {hit['page']}</a> · cosine {hit['score']:.3f}<p>{escape(hit['text'])}</p><small>{hit['chunk_id']}</small></article>"""
            except ValueError as e:
                page += escape(str(e))
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode())


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
