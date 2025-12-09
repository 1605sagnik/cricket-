from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load player stats
df = pd.read_excel("odb.xlsx")

# Clean data
df.columns = df.columns.str.strip()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/wiki', methods=['GET', 'POST'])
def wiki():
    player_data = None
    player_name = None

    if request.method == 'POST':
        player_name = request.form['player'].strip().lower()
        match = df[df['Player'].str.lower().str.contains(player_name, na=False)]

        if not match.empty:
            player_data = match.to_dict(orient='records')[0]
        else:
            player_data = "not_found"

    return render_template('wiki.html', player_data=player_data, player_name=player_name)

if __name__ == '__main__':
    app.run(debug=True)
