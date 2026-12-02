from docxtpl import DocxTemplate

doc = DocxTemplate("template.docx")

context = {
    "materia": "Cálculo Diferencial",
    "catedrático": "Dr. Manuel A. Zúñiga Castillo",
    "fecha": "23 de noviembre del 2026",
    "intro": [
        "El cálculo diferencial es la rama de las matemáticas enfocada en el estudio del cambio continuo.",
        "Esta asignatura constituye una base analítica indispensable.",
        "El presente portafolio de evidencias recopila el trabajo realizado a lo largo del semestre.",
    ],
    "conclusion": [
        "El desarrollo de este portafolio me permitió consolidar de manera ordenada los conceptos fundamentales del cálculo.",
        "El dominio de estas herramientas resulta directamente relevante para mi formación en esta carrera.",
        "La constancia en la resolución de ejercicios a lo largo del curso me ayudó a desarrollar mayor agilidad mental.",
    ],
    "references": [
        "colaboradores de Wikipedia. (2026, 23 febrero). Cálculo diferencial. Wikipedia, la Enciclopedia Libre. https://es.wikipedia.org/wiki/C%C3%A1lculo_diferencial",
        "Madrigal, A. M. G. (s. f.). Cálculo diferencial, ¿por qué y para qué? https://repositorio-uapa.cuaed.unam.mx/repositorio/moodle/pluginfile.php/2763/mod_resource/content/1/UAPA-Calculo-Diferencial/index.html",
    ],
    "works": [{"title": "Funciones"}, {"title": "Límites"}, {"title": "Derivadas"}],
}

doc.render(context)
doc.save("test.docx")
