from flask import Flask, render_template, request
import dataHanlder

app = Flask(__name__)

names = [
    "Reuters",
    "ESPN",
    "The Guardian",
    "Helsingin Sanomat",
    "Ilta-Sanomat",
    "BBC News",
    "Deutsche Welle",
    "France 24",
    "RTE",
    "El Mundo"
]

@app.route("/")
def home():
    info_object = dataHanlder.get_source_info(names)
    return render_template(
        "main.html",
        bias_mean=float(info_object.bias_mean),
        fac_rep_mean=float(info_object.factual_reporting_mean),
        sources=info_object.sources,
        source="No",
        bias_mean_single=0,
        fac_rep_mean_single=0
    )

@app.route("/sourceInfo", methods=['POST'])
def homeWithSource():
    source_name = request.form["sourceName"].strip()
    info_object_names = dataHanlder.get_source_info(names)

    if source_name == "":
        return render_template(
            "main.html",
            bias_mean=info_object_names.bias_mean,
            fac_rep_mean=info_object_names.factual_reporting_mean,
            sources=info_object_names.sources,
            source="No",
            bias_mean_single=0,
            fac_rep_mean_single=0)

    info_object_name = dataHanlder.get_source_info([source_name])

    return render_template(
        "main.html",
        bias_mean=info_object_names.bias_mean,
        fac_rep_mean=info_object_names.factual_reporting_mean,
        sources=info_object_names.sources,
        bias_mean_single=info_object_name.bias_mean,
        fac_rep_mean_single=info_object_name.factual_reporting_mean,
        source=source_name)

if __name__ == "__main__":
    app.run(debug=True)
