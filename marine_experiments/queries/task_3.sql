SELECT type_name, sp.species_name, ROUND(AVG(score), 1) 
AS average_score
FROM experiment_type AS et
LEFT JOIN experiment AS e
ON e.experiment_type_id = et.experiment_type_id 
LEFT JOIN subject AS su
ON su.subject_id = e.subject_id
LEFT JOIN species as sp
ON su.species_id = sp.species_id
GROUP BY et.type_name, sp.species_name
HAVING ROUND(AVG(score), 1) > 5
ORDER BY ROUND(AVG(score), 1) DESC;