from flask import Flask, render_template
from fpl_model import get_top_players_by_position

app = Flask(__name__)

@app.route("/nexteleven")
def nexteleven():
    top_players = get_top_players_by_position()
    return render_template(
        "nexteleven.html",
        goalkeepers=top_players["goalkeepers"],
        defenders=top_players["defenders"],
        midfielders=top_players["midfielders"],
        forwards=top_players["forwards"]
    )

if __name__ == "__main__":
    app.run(debug=True)
