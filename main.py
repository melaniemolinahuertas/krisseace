from flask import Flask
import requests

app = Flask(__name__)

@app.route("/")
def home():

    url = "https://www.seace.gob.pe/"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        r = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        return f"""
        <h1>FUNCIONA</h1>
        <p>Status: {r.status_code}</p>
        <pre>{r.text[:500]}</pre>
        """

    except Exception as e:
        return f"""
        <h1>ERROR</h1>
        <pre>{str(e)}</pre>
        """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)