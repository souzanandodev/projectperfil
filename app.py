from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def formulario():
    return render_template('index.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    fname = request.form['fname']
    lname = request.form['lname']
    email = request.form['email']
    subject = request.form['subject']

    print(f"Mensagem recebida de {fname} {lname} ({email}: {subject})")
    return f"Obrigado pela sua mensagem, {fname}! Sua mensagem foi recebida com sucesso."

if __name__ == '__main__':
    app.run(debug=True)
