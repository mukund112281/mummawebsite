#import schedule
import time
from datetime import datetime
from flask import render_template_string, jsonify
from flask import redirect
from flask import Flask, request,url_for
#from urllib.parse import quote,unquote
from flask import render_template
#from werkzeug.utils import url_

app = Flask(__name__)
app.config["FREEZER_RELATIVE_URLS"] = True


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ganesh_aarti.html')
def ganesh_aarti():
    return render_template('ganesh_aarti.html')


@app.route('/gayatri_mata_aarti.html')
def gayatri_mata_aarti():
    return render_template('gayatri_mata_aarti.html')


@app.route('/laxmi_aarti.html')
def laxmi_aarti():
    return render_template('laxmi_aarti.html')


@app.route('/saraswati_aarti.html')
def saraswati_aarti():
    return render_template('saraswati_aarti.html')


@app.route('/ganga_aarti.html')
def ganga_aarti():
    return render_template('ganga_aarti.html')


@app.route('/kali_mata_aarti.html')
def kali_mata_aarti():
    return render_template('kali_mata_aarti.html')


@app.route('/aarti_santoshi_mata.html')
def aarti_santoshi_mata():
    return render_template('aarti_santoshi_mata.html')


@app.route('/maa_amba_aarti.html')
def maa_amba_aarti():
    return render_template('maa_amba_aarti.html')


@app.route('/vaishno_devi_aarti.html')
def vaishno_devi_aarti():
    return render_template('vaishno_devi_aarti.html')

@app.route('/durga_aarti.html')
def durga_aarti():
    return render_template('durga_aarti.html')

@app.route('/durga_chalisa.html')
def durga_chalisa():
    return render_template('durga_chalisa.html')

@app.route('/hanuman_chalisa.html')
def hanuman_chalisa():
    return render_template('hanuman_chalisa.html')

@app.route('/vindhyeshwari_chalisa.html')
def vindhyeshwari_chalisa():
    return render_template('vindhyeshwari_chalisa.html')

@app.route('/aarti_shrimadbhagwadgeeta.html')
def aarti_shrimadbhagwadgeeta():
    return render_template('aarti_shrimadbhagwadgeeta.html')

@app.route('/gayatri_mahamantra.html')
def gayatri_mahamantra():
    return render_template('gayatri_mahamantra.html')

@app.route('/bajrang_baan.html')
def bajrang_baan():
    return render_template('bajrang_baan.html')

@app.route('/hanuman_ashtak.html')
def hanuman_ashtak():
    return render_template('hanuman_ashtak.html')

@app.route('/om_jai_jagdeesh_hare.html')
def om_jai_jagdeesh_hare():
    return render_template('om_jai_jagdeesh_hare.html')

@app.route('/shree_hanuman_vandan.html')
def shree_hanuman_vandan():
    return render_template('shree_hanuman_vandan.html')

@app.route('/vishnu_bhagwan_ji_ka_dhyaan.html')
def vishnu_bhagwan_ji_ka_dhyaan():
    return render_template('vishnu_bhagwan_ji_ka_dhyaan.html')

@app.route('/maha_mrityunjay_mantra.html')
def maha_mrityunjay_mantra():
    return render_template('maha_mrityunjay_mantra.html')

@app.route('/aarti_brihaspativaar_ki.html')
def aarti_brihaspativaar_ki():
    return render_template('aarti_brihaspativaar_ki.html')

@app.route('/aarti_jai_laxmi_vishnu.html')
def aarti_jai_laxmi_vishnu():
    return render_template('aarti_jai_laxmi_vishnu.html')

@app.route('/aarti_mangalvaar_ki.html')
def aarti_mangalvaar_ki():
    return render_template('aarti_mangalvaar_ki.html')

@app.route('/aarti_shri_kunjbihari_ji_ki.html')
def aarti_shri_kunjbihari_ji_ki():
    return render_template('aarti_shri_kunjbihari_ji_ki.html')

@app.route('/aarti_shri_ramayan_ki.html')
def aarti_shri_ramayan_ki():
    return render_template('aarti_shri_ramayan_ki.html')

@app.route('/aarti_shri_ranchandra_ji_ki.html')
def aarti_shri_ranchandra_ji_ki():
    return render_template('aarti_shri_ranchandra_ji_ki.html')

@app.route('/aarti_shri_satyanarajan_ji_ki.html')
def aarti_shri_satyanarajan_ji_ki():
    return render_template('aarti_shri_satyanarajan_ji_ki.html')

@app.route('/aarti_shri_shiv_ji_ki.html')
def aarti_shri_shiv_ji_ki():
    return render_template('aarti_shri_shiv_ji_ki.html')

@app.route('/aarti_somvaar_ki.html')
def aarti_somvaar_ki():
    return render_template('aarti_somvaar_ki.html')

@app.route('/shri_krishna_chalisa.html')
def shri_krishna_chalisa():
    return render_template('shri_krishna_chalisa.html')

@app.route('/hanuman_maha_mantra.html')
def hanuman_maha_mantra():
    return render_template('hanuman_maha_mantra.html')

@app.route('/gita_saar.html')
def gita_saar():
    return render_template('gita_saar.html')

@app.route('/rudraashtak.html')
def rudraashtak():
    return render_template('rudraashtak.html')

@app.route('/shiv_stuti.html')
def shiv_stuti():
    return render_template('shiv_stuti.html')

@app.route('/aarti_budhvaar.html')
def aarti_budhvaar():
    return render_template('aarti_budhvaar.html')

@app.route('/aarti_ravivaar.html')
def aarti_ravivaar():
    return render_template('aarti_ravivaar.html')

@app.route('/aarti_salasaar_balaji.html')
def aarti_salasaar_balaji():
    return render_template('aarti_salasaar_balaji.html')

@app.route('/aarti_shanivaar.html')
def aarti_shanivaar():
    return render_template('aarti_shanivaar.html')

@app.route('/aarti_shri_saibaba.html')
def aarti_shri_saibaba():
    return render_template('aarti_shri_saibaba.html')

@app.route('/aarti_shukravaar.html')
def aarti_shukravaar():
    return render_template('aarti_shukravaar.html')

@app.route('/aarti_vishwakarma.html')
def aarti_vishwakarma():
    return render_template('aarti_vishwakarma.html')


if __name__ == "__main__":
    app.run(host='0.0.0.0',debug=True, port=5000)
    #app.run(debug=True, port=5000)
