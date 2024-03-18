def save_csv(df, path_dest, name_file):    # Especificar la ruta de destino del archivo csv
    ruta_destino = path_dest + "/" + name_file + ".csv"

    # Exportar el DataFrame a un archivo csv en la ruta especificada
    # El argumento index=False evita que se escriba el índice en el archivo
    df.to_csv(ruta_destino, index=False)

    print(f"El DataFrame se ha exportado a '{ruta_destino}'")
