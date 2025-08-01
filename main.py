from flask import Flask
import random
app = Flask(__name__)
facts = ["Elon Musk, sosyal ağların içeriği görüntülemek için mümkün olduğunca fazla zaman harcamamız için bizi platformun içinde tutmak üzere tasarlandığını iddia ediyor.",
               "2019'da yapılan bir araştırmaya göre, insanların %60'ından fazlası akıllı telefonlarındaki iş mesajlarına işten ayrıldıktan sonraki 15 dakika içinde yanıt veriyor.",
               "2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50'den fazlası kendilerini akıllı telefonlarına bağımlı olarak görüyor.",
               "Elon Musk ayrıca sosyal ağların düzenlenmesini ve kullanıcıların kişisel verilerinin korunmasını savunmaktadır. Sosyal ağların hakkımızda büyük miktarda bilgi topladığını ve bu bilgilerin daha sonra düşüncelerimizi ve davranışlarımızı manipüle etmek için kullanılabileceğini iddia ediyor."]

para = ["yazı","tura"]


@app.route("/")
def ana_sayfa():
    return   f'<h1> Merhaba hoşgeldiniz likten rastgele gerçekleri bulabilirsiniz </h1> <a href=/gercekler>Rastgele bir gerçeği görüntüle!</a>'

@app.route("/")
def ana():
    return   f'<h2> Aşağıdaki linkten yazı tura oynayabilirsiniz </h2> <a href=/para>yazı tura!</a>'


@app.route("/yazi")
def yazi_tura():
    return f'<p>{random.choice(para)} </p>'



@app.route("/gercek")
def gercekler():
    return f'<p>{random.choice(facts)}</p>'

app.run(debug=True)
