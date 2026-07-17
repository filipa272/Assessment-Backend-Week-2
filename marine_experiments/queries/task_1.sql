SELECT su.subject_id, su.subject_name, 
sp.species_name, TO_CHAR(su.date_of_birth , 'YYYY-MM') AS date_of_birth
FROM subject AS su
LEFT JOIN species AS sp
ON sp.species_id = su.species_id
ORDER BY su.date_of_birth DESC;