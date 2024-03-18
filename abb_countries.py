import pandas as pd
from Save_csv import *
import pycountry


def abb_countries():
    # Obtener todos los países del mundo usando pycountry
    paises = list(pycountry.countries)

    # Crear el diccionario con las abreviaciones de tres letras en inglés como llaves y los nombres de los países como valores
    dict_countries = {pais.alpha_3: pais.name.capitalize() for pais in paises}

    df_abb = pd.DataFrame(list(dict_countries.items()),
                          columns=['abb', 'country'])

    return df_abb


if __name__ == '__main__':
    df_abb = abb_countries()
    save_csv(
        df_abb, 'D:/OneDrive/01_Automatizaciones&Modelos/07_Forestry_Plots/Data/Dataframes', 'abb_python')
