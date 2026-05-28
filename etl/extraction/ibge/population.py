import pandas as pd

cor_raca_map = {
    'Total': '95251',
    'Branca': '2776',
    'Preta': '2777',
    'Amarela': '2778',
    'Parda': '2779',
    'Indígena': '2780'
}

sexo_map = {
    'Total': '6794',
    'Homens': '4',
    'Mulheres': '5'
}

# Base URL for the variable 'Pessoas de 6 a 17 anos de idade que frequentavam escola'
base_url_freq_escolar = "https://apisidra.ibge.gov.br/values/t/9606/n6/all"

all_freq_escolar_data = []

for raca_label, raca_code in cor_raca_map.items():
    for sexo_label, sexo_code in sexo_map.items():
        current_url = f"{base_url_freq_escolar}/C86/{raca_code}/C2/{sexo_code}"
        print(f"Fetching data for Cor ou raça: {raca_label}, Sexo: {sexo_label}")

        try:
            temp_df = pd.read_json(current_url)
            # Set the first row as column headers and then drop the first row
            temp_df.columns = temp_df.iloc[0]
            temp_df = temp_df[1:].reset_index(drop=True)

            # Add columns to identify the source of this data slice
            temp_df['Cor ou raça'] = raca_label
            temp_df['Sexo'] = sexo_label

            all_freq_escolar_data.append(temp_df)
        except Exception as e:
            print(f"Error fetching data from {current_url}: {e}")

# Consolidate all fetched data into a single DataFrame
if all_freq_escolar_data:
    consolidated_freq_escolar_df = pd.concat(all_freq_escolar_data, ignore_index=True)

    # Convert 'Valor' column to numeric, coercing errors to NaN
    consolidated_freq_escolar_df['Valor'] = pd.to_numeric(consolidated_freq_escolar_df['Valor'], errors='coerce')

    # Create a combined column for pivoting
    consolidated_freq_escolar_df['Cor_Sexo_Combination'] = consolidated_freq_escolar_df['Cor ou raça'] + ' - ' + consolidated_freq_escolar_df['Sexo']

    # Pivot the table
    pivoted_freq_escolar_df = consolidated_freq_escolar_df.pivot_table(
        index=['Município (Código)', 'Município'],
        columns='Cor_Sexo_Combination',
        values='Valor'
    ).reset_index()

    # Display the head of the pivoted table
    print("\nPivoted table showing frequency of school attendance:")
else:
    print("No data was fetched to consolidate.")

df.write_csv("population.csv")