# extract
# Extracts table data from the NASA Exoplanet Archive (https://exoplanetarchive.ipac.caltech.edu/) using astroquery
# Glossary (https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html):
#  pl_name = Planet name
#  hostname = Star name
#  pl_rade = Planet radius
#  pl_bmasse = Planet mass
#  st_teff = Star temperature
#  st_lum = Star luminosity
#  pl_orbsmax = Planet distance from star
# pscomppars (https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=PSCompPars)
# Why pscomppars and not 'ps' (Planetary Systems)? The Planetary Systems Composite Parameters table is more "definitive," with one row per exoplanet. The Planetary Systems table provides various rows for one object on the contrary, which each entry coming from a different paper.

from astroquery.ipac.nexsci.nasa_exoplanet_archive import NasaExoplanetArchive
def extract_raw_exo_data():
    target_columns = "pl_name, hostname, pl_rade, pl_bmasse, st_teff, st_lum, pl_orbsmax"
    raw_table = NasaExoplanetArchive.query_criteria(
        table="pscomppars",
        select=target_columns
    )
    return raw_table

# running directly from extract.py without going through pipeline, returns raw data
# Added plainly for debugging purposes, and because viewing the table-as-is is also interesting.
# Does not return all rows in terminal.
if __name__ == "__main__":
    exoplanet_data = extract_raw_exo_data()
    print(exoplanet_data)
