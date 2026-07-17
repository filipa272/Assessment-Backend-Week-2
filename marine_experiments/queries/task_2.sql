SELECT experiment_id, su.subject_id, 
sp.species_name AS species, e.experiment_date, 
et.type_name AS experiment_type, 
ROUND(((score * 100) /et.max_score), 2) || '%' AS score
FROM experiment as e
LEFT JOIN subject AS su
ON su.subject_id = e.subject_id
LEFT JOIN species as sp
ON su.species_id = sp.species_id
LEFT JOIN experiment_type as et
ON et.experiment_type_id = e.experiment_type_id
ORDER BY e.experiment_date DESC;